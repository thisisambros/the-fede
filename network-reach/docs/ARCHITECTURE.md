# Network Reach - Architecture Documentation

## System Overview

Network Reach is a network intelligence and CRM platform that helps B2B sales professionals leverage their existing connections to reach decision-makers at target companies.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                       Frontend (Next.js)                     │
│  ┌─────────────┐  ┌──────────────┐  ┌──────────────────┐   │
│  │   Kanban    │  │ Network Tree │  │ Buyer Personas   │   │
│  │   Boards    │  │ Visualization│  │   Management     │   │
│  └─────────────┘  └──────────────┘  └──────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                             │
                             │ REST API
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                     Backend (FastAPI)                        │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                   API Layer                           │   │
│  ├──────────────────────────────────────────────────────┤   │
│  │                Service Layer                          │   │
│  │  • Network Analysis  • Path Finding                   │   │
│  │  • Persona Matching  • Data Ingestion                 │   │
│  ├──────────────────────────────────────────────────────┤   │
│  │                  Data Models                          │   │
│  │  Person | Connection | Company | Persona | Outreach   │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                    Data Layer                                │
│  ┌──────────────┐         ┌──────────────┐                  │
│  │  PostgreSQL  │         │    Neo4j     │                  │
│  │  (Relational)│         │   (Graph)    │                  │
│  └──────────────┘         └──────────────┘                  │
└─────────────────────────────────────────────────────────────┘
                             ▲
                             │
┌─────────────────────────────────────────────────────────────┐
│              Background Tasks (Celery)                       │
│  • LinkedIn data sync    • Email contact import              │
│  • WhatsApp parsing      • Network distance calculation      │
│  • Persona matching      • Relationship strength scoring     │
└─────────────────────────────────────────────────────────────┘
                             ▲
                             │
┌─────────────────────────────────────────────────────────────┐
│                   Data Sources                               │
│  LinkedIn | Gmail | WhatsApp | Twitter/X | CSV Import        │
└─────────────────────────────────────────────────────────────┘
```

## Core Components

### 1. Data Ingestion Pipeline

**Purpose**: Import contacts from multiple sources and create a unified contact database.

**Components**:
- LinkedIn connector (via API or scraping)
- Google People API integration (Gmail contacts)
- WhatsApp export parser
- Twitter/X API integration
- CSV/manual import

**Process Flow**:
1. User authenticates with data source
2. Background task fetches contacts
3. Deduplication and merging logic
4. Create/update Person records
5. Create Connection records
6. Calculate relationship metadata

### 2. Network Analysis Engine

**Purpose**: Analyze the network graph to calculate distances and identify paths.

**Algorithms**:
- **Distance Calculation**: BFS (Breadth-First Search) from the user node
- **Path Finding**: Dijkstra's algorithm weighted by relationship strength
- **Relationship Strength**: Scoring based on:
  - Recency of interaction
  - Frequency of interaction
  - Connection type (colleague > acquaintance)
  - Mutual connections

**Data Structures**:
- Adjacency list representation in PostgreSQL
- Optional: Graph database (Neo4j) for complex queries

### 3. Buyer Persona Intelligence

**Purpose**: Match network contacts against target buyer personas.

**Matching Criteria**:
- Job title keywords
- Seniority level
- Department/function
- Company industry
- Company size
- LinkedIn profile analysis

**Process**:
1. Define buyer personas (manual or AI-assisted)
2. Extract keywords and criteria
3. Score each contact against each persona
4. Rank potential matches
5. Identify contacts at target companies

### 4. Path Discovery

**Purpose**: Find optimal introduction paths to target contacts.

**Algorithm**:
```
function findPaths(user, target, maxDistance):
    paths = []
    queue = [(user, [user])]

    while queue:
        current, path = queue.pop(0)

        if current == target:
            paths.append(path)
            continue

        if len(path) > maxDistance:
            continue

        for neighbor in getConnections(current):
            if neighbor not in path:
                queue.append((neighbor, path + [neighbor]))

    return rankPathsByStrength(paths)
```

**Path Ranking Factors**:
- Shorter paths preferred
- Higher relationship strength along path
- Recency of interactions
- Success rate of past introductions

### 5. Multi-Layer Kanban CRM

**Purpose**: Manage outreach campaigns segmented by network distance.

**Board Structure**:
- One board per distance level (Distance 1, 2, 3+)
- Each board has standard pipeline stages:
  - Identified
  - Introduction Requested
  - Contacted
  - In Discussion
  - Qualified / Disqualified

**Features**:
- Drag-and-drop between stages
- Activity logging
- Reminders and next actions
- Introduction request tracking
- Notes and context

### 6. Network Visualization

**Purpose**: Interactive visual representation of the network.

**Technology**: React Flow or D3.js

**Features**:
- Node types:
  - User (you)
  - Direct connections
  - 2nd degree connections
  - Target personas
  - Target companies
- Edge weights represent relationship strength
- Filtering by company, role, industry
- Highlight paths to specific targets
- Click to see contact details
- Export to image

## Data Models

### Person
Core entity representing a contact.

**Key Fields**:
- Identity: name, emails, phones
- Professional: company, role, industry
- Social: LinkedIn, Twitter profiles
- Network: distance, relationship strength
- Metadata: sources, tags, custom fields

### Connection
Represents a relationship between two people.

**Key Fields**:
- source_person_id, target_person_id
- relationship_type, strength_score
- source_platform
- interaction_frequency, last_interaction

### Company
Target companies and employers.

**Key Fields**:
- name, domain, industry, size
- is_target, target_priority
- LinkedIn profile

### BuyerPersona
Ideal customer profiles.

**Key Fields**:
- name, description
- job_titles, seniority_levels, departments
- target_industries, company_sizes
- pain_points, value_propositions

### Outreach
Tracks outreach campaigns.

**Key Fields**:
- person_id, buyer_persona_id
- network_distance, introduction_path
- pipeline_stage, activities
- next_action, deal_value

## API Design

### RESTful Endpoints

```
/api/persons
  GET    /           - List all contacts
  GET    /:id        - Get contact details
  POST   /           - Create contact
  PUT    /:id        - Update contact
  DELETE /:id        - Delete contact
  GET    /search     - Search contacts
  GET    /:id/paths  - Find paths to this person

/api/connections
  GET    /           - List connections
  POST   /           - Create connection
  GET    /:id        - Get connection details
  PUT    /:id        - Update connection strength

/api/companies
  GET    /           - List companies
  GET    /:id        - Get company details
  POST   /           - Add company
  GET    /:id/people - List people at company

/api/personas
  GET    /           - List buyer personas
  POST   /           - Create persona
  GET    /:id/matches - Find matches for persona

/api/outreaches
  GET    /           - List outreaches (with filters)
  POST   /           - Create outreach
  PUT    /:id        - Update pipeline stage
  GET    /kanban     - Get Kanban board data
  POST   /:id/activity - Log activity

/api/network
  GET    /map        - Get network graph data
  GET    /distance/:n - Get contacts at distance n
  POST   /recalculate - Trigger network recalculation

/api/import
  POST   /linkedin   - Import from LinkedIn
  POST   /gmail      - Import from Gmail
  POST   /whatsapp   - Import WhatsApp contacts
  POST   /csv        - Import from CSV
```

## Technology Choices

### Backend: FastAPI (Python)
**Rationale**:
- Fast development with automatic API docs
- Strong typing with Pydantic
- Async support for I/O-bound tasks
- Great for data processing and ML integration
- Easy integration with data science libraries

### Frontend: Next.js (React)
**Rationale**:
- Modern React framework with SSR
- Great developer experience
- Rich ecosystem for visualization (React Flow, D3.js)
- TypeScript support
- Easy deployment

### Database: PostgreSQL + Neo4j
**Rationale**:
- PostgreSQL: Reliable, feature-rich, JSONB for flexible data
- Neo4j (optional): Native graph queries for complex path finding
- Hybrid approach: Use PostgreSQL primarily, Neo4j for complex graph analytics

### Background Tasks: Celery + Redis
**Rationale**:
- Industry standard for Python async tasks
- Reliable task queue with retries
- Distributed workers for scaling
- Monitoring and scheduling built-in

## Deployment Architecture

```
┌─────────────────────────────────────────┐
│          Load Balancer / CDN            │
└─────────────────────────────────────────┘
                  │
        ┌─────────┴─────────┐
        ▼                   ▼
┌─────────────┐     ┌─────────────┐
│  Next.js    │     │  FastAPI    │
│  Frontend   │     │  Backend    │
│  (Vercel)   │     │  (Railway)  │
└─────────────┘     └─────────────┘
                            │
                ┌───────────┼───────────┐
                ▼           ▼           ▼
        ┌───────────┐ ┌─────────┐ ┌─────────┐
        │PostgreSQL │ │  Redis  │ │  Neo4j  │
        │(Supabase) │ │(Upstash)│ │(Aura)   │
        └───────────┘ └─────────┘ └─────────┘
```

## Security Considerations

1. **Authentication**: OAuth 2.0 for data source connections
2. **API Security**: JWT tokens, rate limiting
3. **Data Privacy**:
   - Encryption at rest and in transit
   - GDPR compliance (data export, deletion)
   - User consent for data collection
4. **Access Control**: User owns their data, no sharing by default
5. **Secrets Management**: Environment variables, never in code

## Scalability Considerations

1. **Database**:
   - Connection pooling
   - Read replicas for queries
   - Partitioning by user_id

2. **API**:
   - Stateless design
   - Horizontal scaling with load balancer
   - Caching frequently accessed data

3. **Background Tasks**:
   - Distribute workers across machines
   - Queue prioritization
   - Batch processing for bulk operations

4. **Frontend**:
   - CDN for static assets
   - Code splitting
   - Lazy loading components
   - Virtualized lists for large datasets

## Future Enhancements

1. **AI/ML Features**:
   - LLM-powered persona generation
   - Automated outreach message writing
   - Relationship strength prediction
   - Churn prediction for contacts

2. **Integrations**:
   - CRM systems (Salesforce, HubSpot)
   - Email automation (SendGrid, Mailgun)
   - Calendar integration for meeting scheduling
   - Slack/Teams notifications

3. **Advanced Analytics**:
   - Network growth over time
   - Conversion funnel analytics
   - A/B testing for outreach messages
   - ROI tracking

4. **Mobile App**:
   - Native iOS/Android apps
   - Quick contact lookup
   - Push notifications for reminders
