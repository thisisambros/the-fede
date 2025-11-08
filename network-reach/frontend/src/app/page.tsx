export default function Home() {
  return (
    <main className="min-h-screen p-8">
      <div className="max-w-6xl mx-auto">
        <h1 className="text-4xl font-bold mb-4">Network Reach</h1>
        <p className="text-xl text-gray-600 mb-8">
          Network intelligence and CRM for B2B sales
        </p>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="p-6 border rounded-lg">
            <h2 className="text-2xl font-semibold mb-2">Network Map</h2>
            <p className="text-gray-600">
              Visualize your connections and identify paths to decision-makers
            </p>
          </div>

          <div className="p-6 border rounded-lg">
            <h2 className="text-2xl font-semibold mb-2">Multi-Layer Kanban</h2>
            <p className="text-gray-600">
              Manage outreach at each degree of separation
            </p>
          </div>

          <div className="p-6 border rounded-lg">
            <h2 className="text-2xl font-semibold mb-2">Buyer Personas</h2>
            <p className="text-gray-600">
              Identify and track target personas in your network
            </p>
          </div>
        </div>

        <div className="mt-12 p-6 bg-blue-50 rounded-lg">
          <h3 className="text-xl font-semibold mb-2">Getting Started</h3>
          <ol className="list-decimal list-inside space-y-2 text-gray-700">
            <li>Connect your data sources (LinkedIn, Gmail, WhatsApp)</li>
            <li>Let the system map your network</li>
            <li>Define your buyer personas</li>
            <li>Discover paths to your target buyers</li>
            <li>Start your outreach campaigns</li>
          </ol>
        </div>
      </div>
    </main>
  )
}
