# Network Reach - Design System

Inspired by Claude.ai's clean, warm, and accessible design language.

## Design Principles

1. **Warmth & Approachability**: Use warm, earthy tones that feel inviting
2. **Clarity & Hierarchy**: Clear information hierarchy for complex data
3. **Subtle & Refined**: Gentle shadows, smooth transitions, understated interactions
4. **Mobile-First**: Optimized for iPhone and mobile use
5. **Accessible**: WCAG 2.1 AA compliant

## Color Palette

### Light Theme (Default)

**Official Claude.ai colors** (extracted from claude.ai website)

```css
Background:
--bg-primary:   #eeece2    /* Claude's warm beige - main background */
--bg-secondary: #FFFFFF    /* Pure white - cards, modals */
--bg-tertiary:  #f5f3ea    /* Slight variation */

Text:
--text-primary:   #3d3929  /* Claude's dark brown - headings, body */
--text-secondary: #6b6556  /* Medium brown - secondary text */
--text-tertiary:  #9a9588  /* Light brown - subtle text */

Borders:
--border-light:  #e0ddd3   /* Subtle dividers */
--border-medium: #d4d0c4   /* Visible borders */

Accent (Claude's Terra Cotta):
--accent-primary: #da7756  /* Claude's brand color - primary actions */
--accent-hover:   #bd5d3a  /* Claude's button color - hover states */
--accent-light:   #f7ebe6  /* Light terra cotta - backgrounds, badges */

Status:
--success: #4A9B7F         /* Green - completed, success */
--warning: #D4A574         /* Amber - attention needed */
--danger:  #CC5C5C         /* Red - errors, deletion */
```

### Dark Theme

Automatically adapts for dark mode preferences.

## Typography

### Font Stack
```css
--font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
```

### Type Scale

**Heading 1** (Hero)
- Size: 2.5rem (40px) / 2rem (32px) on mobile
- Weight: 600 (Semibold)
- Line height: 1.2
- Use: Page titles, hero sections

**Heading 2** (Section)
- Size: 2rem (32px) / 1.5rem (24px) on mobile
- Weight: 600
- Line height: 1.3
- Use: Section headings

**Heading 3** (Subsection)
- Size: 1.5rem (24px) / 1.25rem (20px) on mobile
- Weight: 600
- Line height: 1.4
- Use: Subsection headings, card titles

**Body**
- Size: 1rem (16px)
- Weight: 400
- Line height: 1.6
- Use: Main content

**Small Text**
- Size: 0.875rem (14px)
- Weight: 400
- Line height: 1.5
- Use: Captions, timestamps, metadata

## Spacing

Based on 8px grid system.

```
4px  - Minimal spacing
8px  - Tight spacing
12px - Compact spacing
16px - Default spacing
24px - Comfortable spacing
32px - Generous spacing
48px - Section spacing
64px - Large section spacing
```

## Border Radius

```css
--radius-sm: 6px   /* Buttons, badges */
--radius-md: 10px  /* Cards, inputs */
--radius-lg: 16px  /* Large cards, modals */
```

## Shadows

Subtle, low-contrast shadows for depth.

```css
--shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.04)   /* Subtle elevation */
--shadow-md: 0 2px 8px rgba(0, 0, 0, 0.06)   /* Card hover */
--shadow-lg: 0 4px 16px rgba(0, 0, 0, 0.08)  /* Modals, popovers */
```

## Components

### Buttons

**Primary Button**
```jsx
<button className="btn-primary">Get Started</button>
```
- Background: `--accent-primary`
- Hover: Slight lift + darker shade
- Active: Return to original position
- Use: Primary actions, CTAs

**Secondary Button**
```jsx
<button className="btn-secondary">Cancel</button>
```
- Background: `--bg-secondary`
- Border: `--border-medium`
- Hover: Border color changes to accent
- Use: Secondary actions, cancel

### Cards

```jsx
<div className="card p-6">
  {/* Card content */}
</div>
```
- Background: `--bg-secondary`
- Border: 1px solid `--border-light`
- Radius: `--radius-lg`
- Hover: Elevate shadow

### Inputs

```jsx
<input className="input" type="text" placeholder="Enter name..." />
```
- Border: 1px solid `--border-medium`
- Focus: Accent border + light shadow ring
- Radius: `--radius-md`

### Badges

```jsx
<span className="badge badge-primary">Distance 1</span>
<span className="badge badge-success">Contacted</span>
<span className="badge badge-warning">Pending</span>
```

### Kanban Boards

**Column**
```jsx
<div className="kanban-column p-4">
  <h3>In Progress</h3>
  {/* Cards */}
</div>
```

**Card**
```jsx
<div className="kanban-card">
  <h4>Contact Name</h4>
  <p className="small-text">Title @ Company</p>
</div>
```
- Draggable (cursor: grab)
- Hover: Accent border + shadow
- Active: cursor: grabbing

### Navigation

```jsx
<a className="nav-link" href="/network">Network</a>
<a className="nav-link active" href="/kanban">Kanban</a>
```
- Inactive: `--text-secondary`
- Hover: Darker + subtle background
- Active: Accent color + light background

## Mobile Optimizations

### iPhone-Specific

- Safe areas: Account for notch and home indicator
- Touch targets: Minimum 44x44px
- Bottom navigation: Easy thumb reach
- Swipe gestures: For navigation and actions

### Responsive Breakpoints

```css
/* Mobile first - base styles for mobile */

@media (min-width: 640px) {
  /* Tablets */
}

@media (min-width: 1024px) {
  /* Desktop */
}

@media (min-width: 1280px) {
  /* Large desktop */
}
```

### Mobile-Specific Adjustments

- Reduce heading sizes
- Increase touch target sizes
- Stack layouts vertically
- Hide/collapse less important information
- Use bottom sheets instead of modals
- Optimize kanban for horizontal scroll

## Interactions

### Transitions

Smooth, consistent transitions for polish.

```css
transition: all 0.2s ease;
```

### Hover States

- Buttons: Slight lift (translateY)
- Cards: Elevated shadow
- Links: Color + background change
- Inputs: Border color change

### Loading States

```jsx
<div className="loading">
  {/* Pulsing animation */}
</div>
```

### Focus States

- 2px accent-colored outline
- 2px offset for visibility
- Meets accessibility requirements

## Accessibility

1. **Color Contrast**: All text meets WCAG AA standards
2. **Focus Indicators**: Clear, visible focus states
3. **Touch Targets**: Minimum 44x44px on mobile
4. **Semantic HTML**: Proper heading hierarchy, ARIA labels
5. **Keyboard Navigation**: Full keyboard support
6. **Screen Readers**: Descriptive labels and alt text

## Path Quality Visual System

Each path quality level has its own visual treatment:

```jsx
// Strong Path
<div className="badge badge-success">Strong Path - 80%</div>

// Solid Path
<div className="badge badge-primary">Solid Path - 60%</div>

// Serendipity
<div className="badge badge-warning">Serendipity - 40%</div>

// Long Shot
<div className="badge" style="background: #F5E6D3; color: #8B6914">
  Long Shot - 20%
</div>

// Hail Mary
<div className="badge" style="background: #F5D3D3; color: #8B1414">
  Hail Mary - 5%
</div>
```

## Usage Examples

### Network Card

```jsx
<div className="card p-4">
  <div className="flex items-center gap-3 mb-2">
    <div className="w-12 h-12 bg-accent-light rounded-full" />
    <div>
      <h3 className="heading-3">Sarah Chen</h3>
      <p className="small-text">VP of Retail @ LVMH</p>
    </div>
  </div>
  <div className="flex gap-2 mt-3">
    <span className="badge badge-primary">Distance 1</span>
    <span className="badge badge-success">Strong Connection</span>
  </div>
</div>
```

### Kanban Board Layout

```jsx
<div className="flex gap-4 overflow-x-auto p-6">
  <div className="kanban-column p-4">
    <h3 className="heading-3 mb-4">Identified</h3>
    <div className="space-y-3">
      {/* Kanban cards */}
    </div>
  </div>
  {/* More columns */}
</div>
```

## Design Assets

### Logo
- TBD (placeholder: "NR" monogram in coral)

### Icons
- Use Lucide React for consistency
- 20px default size
- `--text-secondary` color by default

### Illustrations
- Warm, friendly style
- Match color palette
- Use for empty states, onboarding

## References

- Inspired by: Claude.ai, Linear, Notion
- Typography: System fonts for performance
- Colors: Warm, accessible palette
- Interactions: Subtle, refined animations
