import { useState, useEffect } from 'react'

// Polymarket & Kalshi show prediction market odds for sports events.
// Both have public APIs that don't require auth for read access.
// We search their markets by the matchup keywords and display live probabilities.

const POLYMARKET_SEARCH = 'https://gamma-api.polymarket.com/markets?active=true&closed=false&limit=5&q='
const KALSHI_SEARCH = 'https://trading-api.kalshi.com/trade-api/v2/events?status=open&limit=5&search='

function OddsChip({ label, prob, color }) {
  return (
    <div className={`flex flex-col items-center justify-center rounded-xl p-2.5 border min-w-0 ${color}`}>
      <span className="text-lg font-black leading-none">{prob}%</span>
      <span className="text-xs text-slate-400 mt-0.5 truncate max-w-full text-center leading-tight">{label}</span>
    </div>
  )
}

function PolymarketCard({ market }) {
  const parseField = (val) => {
    if (Array.isArray(val)) return val
    try { return val ? JSON.parse(val) : [] } catch { return [] }
  }
  const outcomes = parseField(market.outcomes)
  const prices = parseField(market.outcomePrices)

  const pairs = outcomes.map((o, i) => ({
    label: o,
    prob: Math.round((parseFloat(prices[i] || 0)) * 100),
  })).slice(0, 2)

  if (pairs.length === 0) return null

  return (
    <a
      href={`https://polymarket.com/event/${market.slug || ''}`}
      target="_blank"
      rel="noopener noreferrer"
      className="block bg-navy-900 rounded-xl p-3 border border-navy-600 hover:border-blue-500/40 transition-all group"
    >
      <div className="flex items-center gap-2 mb-2">
        <div className="w-5 h-5 rounded-full bg-blue-500 flex items-center justify-center flex-shrink-0">
          <span className="text-white text-xs font-black">P</span>
        </div>
        <span className="text-xs font-bold text-blue-400 group-hover:text-blue-300">Polymarket</span>
        <span className="text-xs text-emerald-400 ml-auto">● Live</span>
      </div>
      <p className="text-xs text-slate-300 mb-2 line-clamp-2 leading-relaxed">{market.question}</p>
      <div className="grid grid-cols-2 gap-2">
        {pairs.map((p, i) => (
          <OddsChip
            key={i}
            label={p.label}
            prob={p.prob}
            color={i === 0
              ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-400'
              : 'bg-red-500/10 border-red-500/30 text-red-400'}
          />
        ))}
      </div>
    </a>
  )
}

function KalshiCard({ event }) {
  const yes = event.yes_ask != null ? Math.round(event.yes_ask * 100) : null
  const no = yes != null ? 100 - yes : null

  return (
    <a
      href={`https://kalshi.com/markets/${event.event_ticker || ''}`}
      target="_blank"
      rel="noopener noreferrer"
      className="block bg-navy-900 rounded-xl p-3 border border-navy-600 hover:border-purple-500/40 transition-all group"
    >
      <div className="flex items-center gap-2 mb-2">
        <div className="w-5 h-5 rounded-full bg-purple-500 flex items-center justify-center flex-shrink-0">
          <span className="text-white text-xs font-black">K</span>
        </div>
        <span className="text-xs font-bold text-purple-400 group-hover:text-purple-300">Kalshi</span>
        <span className="text-xs text-emerald-400 ml-auto">● Live</span>
      </div>
      <p className="text-xs text-slate-300 mb-2 line-clamp-2 leading-relaxed">{event.title}</p>
      {yes != null && (
        <div className="grid grid-cols-2 gap-2">
          <OddsChip label="Yes" prob={yes} color="bg-emerald-500/10 border-emerald-500/30 text-emerald-400" />
          <OddsChip label="No" prob={no} color="bg-red-500/10 border-red-500/30 text-red-400" />
        </div>
      )}
    </a>
  )
}

export default function MarketOdds({ matchup }) {
  const [polyMarkets, setPolyMarkets] = useState([])
  const [kalshiEvents, setKalshiEvents] = useState([])
  const [loading, setLoading] = useState(false)
  const [hasData, setHasData] = useState(false)

  useEffect(() => {
    if (!matchup) return

    const keywords = matchup
      .replace(/\s+vs\.?\s+/i, ' ')
      .replace(/[^a-zA-Z0-9 ]/g, '')
      .trim()
      .split(' ')
      .slice(0, 3)
      .join(' ')

    setLoading(true)
    setPolyMarkets([])
    setKalshiEvents([])
    setHasData(false)

    const fetchPoly = fetch(`${POLYMARKET_SEARCH}${encodeURIComponent(keywords)}`, {
      headers: { Accept: 'application/json' },
    })
      .then(r => r.ok ? r.json() : [])
      .then(data => {
        const markets = Array.isArray(data) ? data.slice(0, 2) : []
        setPolyMarkets(markets)
        if (markets.length > 0) setHasData(true)
      })
      .catch(() => {})

    const fetchKalshi = fetch(`${KALSHI_SEARCH}${encodeURIComponent(keywords)}`, {
      headers: { Accept: 'application/json' },
    })
      .then(r => r.ok ? r.json() : {})
      .then(data => {
        const events = Array.isArray(data?.events) ? data.events.slice(0, 2) : []
        setKalshiEvents(events)
        if (events.length > 0) setHasData(true)
      })
      .catch(() => {})

    Promise.all([fetchPoly, fetchKalshi]).finally(() => setLoading(false))
  }, [matchup])

  if (loading) {
    return (
      <div className="border-t border-navy-600 pt-4 mt-4">
        <p className="text-xs font-bold text-slate-400 uppercase tracking-wide mb-3 flex items-center gap-2">
          <span>📊</span> Market Odds
          <span className="inline-block w-3 h-3 border border-slate-500 border-t-transparent rounded-full animate-spin ml-1" />
        </p>
        <div className="space-y-2">
          {[1, 2].map(i => (
            <div key={i} className="bg-navy-900 rounded-xl p-3 border border-navy-700 animate-pulse h-24" />
          ))}
        </div>
      </div>
    )
  }

  if (!hasData) return null

  return (
    <div className="border-t border-navy-600 pt-4 mt-4">
      <p className="text-xs font-bold text-slate-400 uppercase tracking-wide mb-3 flex items-center gap-2">
        <span>📊</span> Prediction Market Odds
        <span className="text-xs text-slate-600 font-normal normal-case ml-auto">Live markets</span>
      </p>
      <div className="space-y-2">
        {polyMarkets.map((m, i) => <PolymarketCard key={i} market={m} />)}
        {kalshiEvents.map((e, i) => <KalshiCard key={i} event={e} />)}
      </div>
      <p className="text-xs text-slate-600 mt-2 text-center">
        Tap to trade on Polymarket or Kalshi
      </p>
    </div>
  )
}
