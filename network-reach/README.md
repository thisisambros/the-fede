# Network Reach

A network intelligence and CRM application designed to map your professional connections and identify optimal paths to reach decision-makers at target companies.

## 🎯 Problem Statement

In B2B sales, especially in industries like fashion retail, your existing network is your most valuable asset. However, it's difficult to:
- Understand who you know across multiple platforms (LinkedIn, email, WhatsApp, etc.)
- Identify paths to decision-makers at target companies
- Track which connections could introduce you to potential buyers
- Manage outreach across different degrees of separation

## 💡 Solution

Network Reach aggregates your contact data from multiple sources and creates an intelligent map of your professional network, showing:

1. **Network Distance Visualization**: See people at distance 1 (direct contacts), distance 2 (friend-of-friend), and beyond
2. **Buyer Persona Matching**: Automatically identify target buyer personas based on your business domain
3. **Path Discovery**: Find the optimal paths to reach decision-makers through your network
4. **Multi-Layer Kanban CRM**: Manage your outreach pipeline at each network distance level
5. **Network Tree View**: Visualize how your network intersects with target companies

## 🏗️ Architecture

### Data Sources
- LinkedIn connections and profiles
- Email contacts (Gmail, Outlook, etc.)
- WhatsApp contacts
- Twitter/X followers
- Manual imports (CSV, etc.)

### Core Features

#### 1. Network Mapping Engine
- Aggregate contacts from multiple sources
- De-duplicate and merge contact records
- Calculate relationship distances
- Identify company affiliations and roles

#### 2. Buyer Persona Intelligence
- Analyze your domain/business to generate buyer personas
- Match personas against your network
- Identify decision-makers at target companies

#### 3. Path Finding
- Calculate optimal introduction paths
- Rank paths by relationship strength
- Suggest outreach strategies

#### 4. Multi-Layer Kanban CRM
Each network distance level has its own Kanban board:
- **Distance 1**: Direct contacts you can reach immediately
- **Distance 2**: Contacts requiring one introduction
- **Distance 3+**: Extended network requiring multiple hops

Pipeline stages per board:
- Identified
- Introduction Requested
- Contacted
- In Discussion
- Qualified/Disqualified

#### 5. Network Tree Visualization
- Interactive tree showing your network structure
- Highlight paths to target companies/personas
- Filter by company, role, industry, etc.

## 🛠️ Tech Stack

### Backend
- **Python 3.11+** with FastAPI
- **PostgreSQL** for contact and relationship data
- **Neo4j** (optional) for advanced graph queries
- **Celery** for background data ingestion tasks

### Frontend
- **Next.js 14+** with TypeScript
- **React Flow** for network visualization
- **Tailwind CSS** for styling
- **shadcn/ui** for UI components
- **Tanstack Query** for data fetching
- **Zustand** for state management

### Data Processing
- **LinkedIn API** (when available) or scraping tools
- **Google People API** for Gmail contacts
- **WhatsApp export parser**
- **Twitter/X API** for followers

## 📊 Data Model

### Core Entities

**Person**
- ID
- Name
- Email(s)
- Phone(s)
- Social profiles (LinkedIn, Twitter, etc.)
- Current company
- Role/title
- Industry
- Source(s) of contact data

**Connection**
- Source person ID
- Target person ID
- Relationship type (colleague, friend, etc.)
- Strength score
- Source platform

**Company**
- ID
- Name
- Industry
- Domain
- Target priority

**BuyerPersona**
- ID
- Title
- Role description
- Company size
- Industry
- Pain points

**Outreach**
- Person ID
- Network distance
- Pipeline stage
- Notes
- Next action
- Last contacted
- Introduction path

## 🚀 Getting Started

(Coming soon)

## 🗺️ Roadmap

### Phase 1: Foundation
- [ ] Data ingestion pipeline (LinkedIn, email, WhatsApp)
- [ ] Contact deduplication and merging
- [ ] Basic network distance calculation
- [ ] Simple contact list view

### Phase 2: Intelligence
- [ ] Buyer persona definition and matching
- [ ] Path-finding algorithm
- [ ] Target company identification
- [ ] Relationship strength scoring

### Phase 3: CRM Features
- [ ] Multi-layer Kanban boards
- [ ] Pipeline stage management
- [ ] Notes and activity tracking
- [ ] Introduction request templates

### Phase 4: Visualization
- [ ] Network tree view
- [ ] Interactive graph visualization
- [ ] Company intersection highlights
- [ ] Path visualization

### Phase 5: Automation
- [ ] Automated data refresh
- [ ] Introduction email templates
- [ ] Reminder system
- [ ] Analytics and reporting

## 🤝 Use Cases

### Fashion/Retail Sales (Primary)
You work at Sartiq and want to sell to fashion brands and retailers. The app:
1. Imports your LinkedIn, email, and WhatsApp contacts
2. Identifies people working at Zara, H&M, Nordstrom, etc.
3. Shows you that your friend Sarah knows the Head of Digital at Zara
4. Suggests asking Sarah for an introduction
5. Tracks the introduction request and subsequent outreach in the Kanban

### General B2B Sales
- SaaS companies selling to enterprises
- Consultants looking for clients
- Investors seeking deal flow through their network

## 📄 License

MIT License

## 🙏 Acknowledgments

Inspired by the reality that in B2B sales, your network is your most valuable asset, but most tools don't help you leverage it effectively.
