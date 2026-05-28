export default function SkeletonLoader() {
  return (
    <div className="card p-4 animate-pulse">
      <div className="flex items-start gap-3 mb-4">
        <div className="w-8 h-8 bg-navy-700 rounded-lg" />
        <div className="flex-1">
          <div className="h-3 bg-navy-700 rounded w-16 mb-2" />
          <div className="h-5 bg-navy-700 rounded w-48" />
        </div>
      </div>

      <div className="bg-navy-700/50 border border-gold-500/10 rounded-2xl p-4 mb-4">
        <div className="h-3 bg-navy-600 rounded w-20 mb-2" />
        <div className="h-8 bg-navy-600 rounded w-40 mb-2" />
        <div className="h-3 bg-navy-600 rounded w-full" />
      </div>

      <div className="mb-4">
        <div className="flex justify-between mb-2">
          <div className="h-3 bg-navy-700 rounded w-20" />
          <div className="h-3 bg-navy-700 rounded w-16" />
        </div>
        <div className="h-2.5 bg-navy-700 rounded-full">
          <div className="h-full bg-navy-600 rounded-full w-3/4" />
        </div>
      </div>

      <div className="flex flex-wrap gap-2 mb-4">
        {[80, 120, 100, 90, 110].map((w, i) => (
          <div key={i} className="h-6 bg-navy-700 rounded-full" style={{ width: w }} />
        ))}
      </div>

      <div className="border-t border-navy-700 pt-4 space-y-2">
        {[1, 2, 3].map(i => (
          <div key={i} className="flex gap-3">
            <div className="w-12 h-12 bg-navy-700 rounded-xl flex-shrink-0" />
            <div className="flex-1">
              <div className="h-4 bg-navy-700 rounded w-32 mb-1.5" />
              <div className="h-3 bg-navy-700 rounded w-20 mb-1.5" />
              <div className="h-3 bg-navy-700 rounded w-full" />
            </div>
          </div>
        ))}
      </div>

      <div className="text-center mt-6">
        <p className="text-sm text-gold-400 font-semibold animate-pulse">
          🎙️ The Analyst is breaking down the matchup...
        </p>
      </div>
    </div>
  )
}
