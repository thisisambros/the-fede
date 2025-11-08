'use client'

export default function NetworkTree() {
  return (
    <div className="p-6">
      <h2 className="text-2xl font-bold mb-4">Network Visualization</h2>
      <div className="border rounded-lg h-96 flex items-center justify-center bg-gray-50">
        <p className="text-gray-500">
          Network tree visualization will be rendered here using React Flow
        </p>
      </div>
      <div className="mt-4 flex gap-4">
        <div className="flex items-center gap-2">
          <div className="w-4 h-4 bg-blue-500 rounded-full"></div>
          <span className="text-sm">You</span>
        </div>
        <div className="flex items-center gap-2">
          <div className="w-4 h-4 bg-green-500 rounded-full"></div>
          <span className="text-sm">Direct Connections</span>
        </div>
        <div className="flex items-center gap-2">
          <div className="w-4 h-4 bg-yellow-500 rounded-full"></div>
          <span className="text-sm">2nd Degree</span>
        </div>
        <div className="flex items-center gap-2">
          <div className="w-4 h-4 bg-red-500 rounded-full"></div>
          <span className="text-sm">Target Personas</span>
        </div>
      </div>
    </div>
  )
}
