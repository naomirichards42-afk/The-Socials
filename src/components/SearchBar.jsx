import { useState } from 'react'

const SUGGESTIONS = [
  'Lakers vs Celtics',
  'Chiefs vs Ravens',
  'Yankees vs Red Sox',
  'Cowboys vs Eagles',
  'Warriors vs Suns',
  'Packers vs Bears',
  'Man City vs Arsenal',
  'Canelo vs Munguia',
]

export default function SearchBar({ onSearch, loading }) {
  const [value, setValue] = useState('')
  const [focused, setFocused] = useState(false)

  const handleSubmit = (e) => {
    e.preventDefault()
    if (value.trim() && !loading) {
      onSearch(value.trim())
    }
  }

  const handleSuggestion = (s) => {
    setValue(s)
    onSearch(s)
  }

  return (
    <div className="w-full">
      <form onSubmit={handleSubmit} className="relative">
        <div className={`flex items-center gap-2 bg-navy-800 border-2 rounded-2xl px-4 py-3 transition-all duration-200 ${
          focused ? 'border-gold-500 shadow-lg shadow-gold-500/10' : 'border-navy-600'
        }`}>
          <span className="text-xl flex-shrink-0">🏆</span>
          <input
            type="text"
            value={value}
            onChange={(e) => setValue(e.target.value.slice(0, 500))}
            onFocus={() => setFocused(true)}
            onBlur={() => setFocused(false)}
            placeholder="Enter any game or matchup..."
            className="flex-1 bg-transparent text-white placeholder-slate-500 text-base font-medium focus:outline-none min-w-0"
            disabled={loading}
            autoCorrect="off"
            autoCapitalize="off"
            spellCheck="false"
          />
          {value && !loading && (
            <button
              type="button"
              onClick={() => setValue('')}
              className="text-slate-500 hover:text-white p-1 rounded-lg flex-shrink-0"
            >
              ✕
            </button>
          )}
        </div>

        <button
          type="submit"
          disabled={!value.trim() || loading}
          className="btn-primary w-full mt-3 flex items-center justify-center gap-2"
        >
          {loading ? (
            <>
              <span className="inline-block w-5 h-5 border-2 border-navy-900 border-t-transparent rounded-full animate-spin" />
              <span>Analyzing...</span>
            </>
          ) : (
            <>
              <span>🎯</span>
              <span>Get The Pick</span>
            </>
          )}
        </button>
      </form>

      {!loading && (
        <div className="mt-4">
          <p className="text-xs text-slate-500 mb-2 font-medium uppercase tracking-wide">Quick picks</p>
          <div className="flex flex-wrap gap-2">
            {SUGGESTIONS.map((s) => (
              <button
                key={s}
                onClick={() => handleSuggestion(s)}
                className="px-3 py-1.5 bg-navy-700 hover:bg-navy-600 border border-navy-600 hover:border-gold-500/50 text-slate-300 hover:text-white rounded-xl text-xs font-medium transition-all duration-150 active:scale-95"
              >
                {s}
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}
