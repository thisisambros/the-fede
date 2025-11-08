"""
Path finding service for discovering introduction paths to target contacts.

Includes multiple path quality categories from "Strong Path" to "Hail Mary".
"""

from typing import List, Dict, Optional
from enum import Enum
from dataclasses import dataclass


class PathQuality(str, Enum):
    """
    Quality/confidence levels for introduction paths.
    """
    STRONG_PATH = "strong_path"  # Direct connection with high relationship strength
    SOLID_PATH = "solid_path"  # 2-3 hops with decent relationship strength
    SERENDIPITY = "serendipity"  # Someone who looks important/well-connected, might know your target
    LONG_SHOT = "long_shot"  # Weak connections, many hops, but technically possible
    HAIL_MARY = "hail_mary"  # Almost zero chance, but hey, you're desperate


@dataclass
class IntroductionPath:
    """Represents a path from you to a target contact"""
    target_person_id: int
    path: List[int]  # List of person IDs forming the path
    distance: int  # Number of hops
    quality: PathQuality
    strength_score: float  # 0.0 to 1.0
    reasoning: str  # Why this path was suggested
    success_probability: float  # 0.0 to 1.0, estimated likelihood of success


class PathFinder:
    """
    Find introduction paths to target contacts.
    """

    def __init__(self, db_session):
        self.db = db_session

    def find_paths(
        self,
        user_id: int,
        target_id: int,
        max_distance: int = 4,
        include_desperate: bool = True
    ) -> List[IntroductionPath]:
        """
        Find all possible paths from user to target, categorized by quality.

        Args:
            user_id: Your person ID
            target_id: Target person ID
            max_distance: Maximum number of hops to consider
            include_desperate: Whether to include Hail Mary paths

        Returns:
            List of IntroductionPath objects, sorted by quality
        """
        paths = []

        # TODO: Implement actual graph traversal
        # This is a placeholder for the algorithm

        # Categorize paths by quality
        for path in self._find_all_paths(user_id, target_id, max_distance):
            quality, reasoning = self._categorize_path(path)

            if quality == PathQuality.HAIL_MARY and not include_desperate:
                continue

            paths.append(IntroductionPath(
                target_person_id=target_id,
                path=path,
                distance=len(path) - 1,
                quality=quality,
                strength_score=self._calculate_path_strength(path),
                reasoning=reasoning,
                success_probability=self._estimate_success(path, quality)
            ))

        return sorted(paths, key=lambda p: (
            self._quality_rank(p.quality),
            -p.success_probability
        ))

    def _categorize_path(self, path: List[int]) -> tuple[PathQuality, str]:
        """
        Categorize a path based on distance, strength, and other factors.

        Returns:
            (PathQuality, reasoning)
        """
        distance = len(path) - 1
        strength = self._calculate_path_strength(path)

        # Strong Path: Direct connection (distance 1) with high strength
        if distance == 1 and strength > 0.7:
            return (
                PathQuality.STRONG_PATH,
                "You have a strong direct connection. Just reach out!"
            )

        # Solid Path: 2-3 hops with decent strength
        if distance <= 3 and strength > 0.5:
            return (
                PathQuality.SOLID_PATH,
                f"Reasonable {distance}-hop path with decent relationship strength."
            )

        # Serendipity: Someone important/well-connected who might know the target
        # even though we can't prove it from the data
        if self._is_serendipity_candidate(path):
            connector = self._get_person(path[1]) if len(path) > 1 else None
            return (
                PathQuality.SERENDIPITY,
                f"Your connection {connector.get('name', 'someone')} looks well-connected "
                f"in {connector.get('industry', 'the industry')}. "
                f"They might know your target even if we can't prove it. Worth a shot!"
            )

        # Long Shot: Weak or long path, but technically feasible
        if distance <= 4 and strength > 0.2:
            return (
                PathQuality.LONG_SHOT,
                f"This is a {distance}-hop path with weak connections. "
                f"Low probability but technically possible."
            )

        # Hail Mary: You're scraping the bottom of the barrel
        return (
            PathQuality.HAIL_MARY,
            f"Look, this is a {distance}-hop path through people you barely know. "
            f"The chances of this working are approximately the same as winning "
            f"the lottery. But desperate times call for desperate measures, right? "
            f"Just promise me you'll try the better options first."
        )

    def _is_serendipity_candidate(self, path: List[int]) -> bool:
        """
        Determine if a path qualifies as a serendipity opportunity.

        Criteria:
        - The intermediary is in a senior position (C-level, VP, etc.)
        - The intermediary is in the same industry as the target
        - The intermediary has many connections (hub in the network)
        - The intermediary works/worked at a prestigious company
        """
        if len(path) < 2:
            return False

        connector_id = path[1]
        connector = self._get_person(connector_id)
        target = self._get_person(path[-1])

        # Check if connector is senior
        is_senior = any(
            title in (connector.get('current_role', '').lower())
            for title in ['ceo', 'cto', 'cfo', 'vp', 'director', 'head of', 'chief']
        )

        # Check if same industry
        same_industry = (
            connector.get('industry') == target.get('industry')
            if connector.get('industry') and target.get('industry')
            else False
        )

        # Check if highly connected (TODO: calculate from connections)
        is_hub = self._is_network_hub(connector_id)

        # Serendipity if at least 2 of the 3 criteria are met
        criteria_met = sum([is_senior, same_industry, is_hub])
        return criteria_met >= 2

    def _calculate_path_strength(self, path: List[int]) -> float:
        """
        Calculate overall strength of a path.

        Uses the weakest link principle: strength = min(all connection strengths)
        """
        if len(path) < 2:
            return 0.0

        strengths = []
        for i in range(len(path) - 1):
            strength = self._get_connection_strength(path[i], path[i + 1])
            strengths.append(strength)

        # Weakest link determines path strength
        return min(strengths) if strengths else 0.0

    def _estimate_success(self, path: List[int], quality: PathQuality) -> float:
        """
        Estimate probability of successful introduction.
        """
        base_probabilities = {
            PathQuality.STRONG_PATH: 0.8,
            PathQuality.SOLID_PATH: 0.6,
            PathQuality.SERENDIPITY: 0.4,  # Unknown, could be higher!
            PathQuality.LONG_SHOT: 0.2,
            PathQuality.HAIL_MARY: 0.05,  # Hey, there's still a chance!
        }

        base = base_probabilities.get(quality, 0.1)

        # Adjust based on path strength
        strength = self._calculate_path_strength(path)
        adjusted = base * (0.5 + 0.5 * strength)

        return round(adjusted, 2)

    def _quality_rank(self, quality: PathQuality) -> int:
        """Rank quality for sorting (lower is better)"""
        ranks = {
            PathQuality.STRONG_PATH: 0,
            PathQuality.SOLID_PATH: 1,
            PathQuality.SERENDIPITY: 2,
            PathQuality.LONG_SHOT: 3,
            PathQuality.HAIL_MARY: 4,
        }
        return ranks.get(quality, 99)

    # Placeholder methods - to be implemented with actual DB queries

    def _find_all_paths(self, user_id: int, target_id: int, max_distance: int) -> List[List[int]]:
        """Find all paths using BFS or graph query"""
        # TODO: Implement with actual graph traversal
        return []

    def _get_person(self, person_id: int) -> Dict:
        """Get person details from DB"""
        # TODO: Implement
        return {}

    def _get_connection_strength(self, person1_id: int, person2_id: int) -> float:
        """Get relationship strength between two people"""
        # TODO: Implement
        return 0.5

    def _is_network_hub(self, person_id: int) -> bool:
        """Check if person is a hub (many connections)"""
        # TODO: Implement - check if they have 100+ connections
        return False


# Example usage and response format
"""
Example API response:

{
  "target": {
    "id": 123,
    "name": "Jane Doe",
    "title": "Head of Digital",
    "company": "Zara"
  },
  "paths": [
    {
      "quality": "strong_path",
      "distance": 1,
      "path": [
        {"id": 1, "name": "You"},
        {"id": 123, "name": "Jane Doe"}
      ],
      "strength_score": 0.85,
      "reasoning": "You have a strong direct connection. Just reach out!",
      "success_probability": 0.8,
      "suggested_action": "Send a direct message on LinkedIn"
    },
    {
      "quality": "serendipity",
      "distance": 2,
      "path": [
        {"id": 1, "name": "You"},
        {"id": 45, "name": "Sarah Chen", "title": "VP of Retail at LVMH"},
        {"id": 123, "name": "Jane Doe"}
      ],
      "strength_score": 0.6,
      "reasoning": "Your connection Sarah Chen looks well-connected in Fashion. They might know your target even if we can't prove it. Worth a shot!",
      "success_probability": 0.4,
      "suggested_action": "Ask Sarah if she knows anyone at Zara"
    },
    {
      "quality": "hail_mary",
      "distance": 5,
      "path": [...],
      "strength_score": 0.15,
      "reasoning": "Look, this is a 5-hop path through people you barely know. The chances of this working are approximately the same as winning the lottery. But desperate times call for desperate measures, right? Just promise me you'll try the better options first.",
      "success_probability": 0.05,
      "suggested_action": "Maybe just send a cold email instead?"
    }
  ]
}
"""
