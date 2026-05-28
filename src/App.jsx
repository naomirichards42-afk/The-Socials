import { useState, useCallback } from 'react'
import SearchBar from './components/SearchBar.jsx'
import PickCard from './components/PickCard.jsx'
import History from './components/History.jsx'
import SetupScreen from './components/SetupScreen.jsx'
import SkeletonLoader from './components/SkeletonLoader.jsx'
import { getPickAnalysis } from './api/claude.js'

const HISTORY_KEY = 'socials_picks_history'
const API_KEY_STORAGE = 'socials_api_key'
const MAX_HISTORY = 10

function loadHistory() {
  try {
    return JSON.parse(localStorage.getItem(HISTORY_KEY) || '[]')
  } catch {
    return []
  }
}

function saveHistory(items) {
  try {
    localStorage.setItem(HISTORY_KEY, JSON.stringify(items))
  } catch {}
}

function getApiKey() {
  return import.meta.env.VITE_ANTHROPIC_API_KEY || localStorage.getItem(API_KEY_STORAGE) || ''
}

export default function App() {
  const [apiKey, setApiKey] = useState(getApiKey)
  const [pick, setPick] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [history, setHistory] = useState(loadHistory)
  const [currentQuery, setCurrentQuery] = useState('')

  const handleSaveKey = (key) => {
    localStorage.setItem(API_KEY_STORAGE, key)
    setApiKey(key)
  }

  const handleSearch = useCallback(async (query) => {
    if (loading) return
    setCurrentQuery(query)
    setLoading(true)
    setError('')
    setPick(null)

    // Scroll to top on mobile
    window.scrollTo({ top: 0, behavior: 'smooth' })

    try {
      const result = await getPickAnalysis(apiKey, query)
      setPick(result)

      const newEntry = {
        query,
        matchup: result.matchup,
        sport: result.sport,
        pick: result.mainPick?.bet,
        timestamp: Date.now(),
      }

      setHistory(prev => {
        const filtered = prev.filter(h => h.query.toLowerCase() !== query.toLowerCase())
        const updated = [newEntry, ...filtered].slice(0, MAX_HISTORY)
        saveHistory(updated)
        return updated
      })
    } catch (err) {
      setError(err.message || 'Something went wrong. Please try again.')
    } finally {
      setLoading(false)
    }
  }, [apiKey, loading])

  const handleClearHistory = () => {
    setHistory([])
    saveHistory([])
  }

  if (!apiKey) {
    return <SetupScreen onSave={handleSaveKey} />
  }

  return (
    <div className="min-h-screen bg-navy-950">
      {/* Header */}
      <header className="sticky top-0 z-10 bg-navy-950/95 backdrop-blur-sm border-b border-navy-800 px-4 py-3">
        <div className="max-w-lg mx-auto flex items-center justify-between">
          <div className="flex items-center gap-2">
            <span className="text-xl">🎯</span>
            <div>
              <h1 className="text-base font-black text-white leading-tight">The Socials Picks</h1>
              <p className="text-xs text-gold-400 font-semibold leading-tight">AI Sports Analyst</p>
            </div>
          </div>
          <button
            onClick={() => {
              if (confirm('Remove API key and return to setup?')) {
                localStorage.removeItem(API_KEY_STORAGE)
                setApiKey('')
              }
            }}
            className="text-xs text-slate-600 hover:text-slate-400 transition-colors px-2 py-1"
          >
            ⚙
          </button>
        </div>
      </header>

      <main className="max-w-lg mx-auto px-4 py-5 pb-16">
        {/* Search */}
        <div className="mb-6">
          <SearchBar onSearch={handleSearch} loading={loading} />
        </div>

        {/* Error */}
        {error && (
          <div className="bg-red-500/10 border border-red-500/30 rounded-2xl p-4 mb-5 animate-fade-in">
            <div className="flex items-start gap-3">
              <span className="text-lg flex-shrink-0">⚠️</span>
              <div>
                <p className="text-sm font-semibold text-red-400">Analysis Failed</p>
                <p className="text-xs text-red-300/70 mt-0.5">{error}</p>
                <button
                  onClick={() => currentQuery && handleSearch(currentQuery)}
                  className="mt-2 text-xs font-semibold text-red-400 hover:text-red-300 underline"
                >
                  Try again
                </button>
              </div>
            </div>
          </div>
        )}

        {/* Loading Skeleton */}
        {loading && <SkeletonLoader />}

        {/* Pick Result */}
        {!loading && pick && (
          <PickCard pick={pick} query={currentQuery} />
        )}

        {/* Empty state */}
        {!loading && !pick && !error && (
          <div className="text-center py-8">
            <div className="text-5xl mb-3">🏆</div>
            <h2 className="text-lg font-bold text-white mb-1">Ready to analyze</h2>
            <p className="text-sm text-slate-500 max-w-xs mx-auto">
              Enter any game — NFL, NBA, MLB, NHL, Soccer, UFC, Boxing, and more
            </p>
          </div>
        )}

        {/* History */}
        {!loading && (
          <History
            items={history}
            onSelect={handleSearch}
            onClear={handleClearHistory}
          />
        )}
      </main>
    </div>
  )
}
