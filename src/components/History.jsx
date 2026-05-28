const SPORT_ICONS = {
  NFL: '🏈', NBA: '🏀', MLB: '⚾', NHL: '🏒',
  Soccer: '⚽', UFC: '🥊', Boxing: '🥊', Tennis: '🎾', Golf: '⛳',
}

export default function History({ items, onSelect, onClear }) {
  if (!items || items.length === 0) return null

  return (
    <div className="mt-6">
      <div className="flex items-center justify-between mb-3">
        <p className="text-xs font-bold text-slate-400 uppercase tracking-wide">Recent Picks</p>
        <button
          onClick={onClear}
          className="text-xs text-slate-600 hover:text-red-400 transition-colors"
        >
          Clear all
        </button>
      </div>
      <div className="space-y-2">
        {items.map((item, i) => (
          <button
            key={item.timestamp || i}
            onClick={() => onSelect(item.query)}
            className="w-full text-left bg-navy-800 hover:bg-navy-700 border border-navy-600 hover:border-gold-500/30 rounded-xl px-3 py-2.5 transition-all duration-150 active:scale-[0.98] group"
          >
            <div className="flex items-center gap-2">
              <span className="text-sm flex-shrink-0">
                {SPORT_ICONS[item.sport] || '🏆'}
              </span>
              <div className="flex-1 min-w-0">
                <p className="text-sm font-semibold text-white truncate group-hover:text-gold-400 transition-colors">
                  {item.matchup || item.query}
                </p>
                {item.pick && (
                  <p className="text-xs text-slate-500 truncate">{item.pick}</p>
                )}
              </div>
              <span className="text-slate-600 group-hover:text-gold-500 text-xs flex-shrink-0">→</span>
            </div>
          </button>
        ))}
      </div>
    </div>
  )
}
