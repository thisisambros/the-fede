'use client'

interface KanbanBoardProps {
  distance: number // Network distance (1, 2, 3, etc.)
}

export default function KanbanBoard({ distance }: KanbanBoardProps) {
  const stages = [
    'Identified',
    'Introduction Requested',
    'Contacted',
    'In Discussion',
    'Qualified',
  ]

  return (
    <div className="p-6">
      <h2 className="text-2xl font-bold mb-4">
        Distance {distance} Outreach Pipeline
      </h2>

      <div className="flex gap-4 overflow-x-auto">
        {stages.map((stage) => (
          <div
            key={stage}
            className="flex-shrink-0 w-72 bg-gray-100 rounded-lg p-4"
          >
            <h3 className="font-semibold mb-4">{stage}</h3>
            <div className="space-y-2">
              {/* Cards will go here */}
              <div className="bg-white p-3 rounded shadow-sm">
                <p className="font-medium">Sample Contact</p>
                <p className="text-sm text-gray-600">Head of Digital @ Brand X</p>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
