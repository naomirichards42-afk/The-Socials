import { useState } from 'react'
import MarketOdds from './MarketOdds.jsx'

const CONFIDENCE_LABELS = {
  1: 'Weak', 2: 'Weak', 3: 'Lean', 4: 'Lean', 5: 'Lean',
  6: 'Lean', 7: 'Good', 8: 'Strong', 9: 'Strong', 10: 'Lock 🔒',
}

const CONFIDENCE_COLORS = {
  1: 'bg-red-500', 2: 'bg-red-500', 3: 'bg-orange-400',
  4: 'bg-orange-400', 5: 'bg-orange-400', 6: 'bg-yellow-400',
  7: 'bg-yellow-400', 8: 'bg-green-400', 9: 'bg-green-400', 10: 'bg-emerald-400',
}

const RISK_STYLES = {
  Low: { bg: 'bg-emerald-500/15', text: 'text-emerald-400', border: 'border-emerald-500/30', icon: '🟢' },
  Medium: { bg: 'bg-yellow-500/15', text: 'text-yellow-400', border: 'border-yellow-500/30', icon: '🟡' },
  High: { bg: 'bg-red-500/15', text: 'text-red-400', border: 'border-red-500/30', icon: '🔴' },
}

const SPORT_ICONS = {
  NFL: '🏈', NBA: '🏀', MLB: '⚾', NHL: '🏒', NCAA: '🏟️',
  MLS: '⚽', Soccer: '⚽', 'Premier League': '⚽', UFC: '🥊', MMA: '🥊',
  Boxing: '🥊', Tennis: '🎾', Golf: '⛳', NASCAR: '🏎️', F1: '🏎️',
}

function Section({ title, icon, children }) {
  const [open, setOpen] = useState(true)
  return (
    <div className="border-t border-navy-600 pt-4 mt-4">
      <button
        onClick={() => setOpen(o => !o)}
        className="flex items-center justify-between w-full mb-3 group"
      >
        <span className="flex items-center gap-2 text-sm font-bold text-slate-300 uppercase tracking-wide">
          <span>{icon}</span> {title}
        </span>
        <span className="text-slate-500 group-hover:text-white transition-colors text-xs">
          {open ? '▲' : '▼'}
        </span>
      </button>
      {open && children}
    </div>
  )
}

function TeamCard({ team }) {
  return (
    <div className="bg-navy-900 rounded-xl p-3 border border-navy-600">
      <p className="font-bold text-white text-sm mb-2">{team.name}</p>
      {team.keyStats && (
        <p className="text-xs text-slate-400 mb-2 italic">{team.keyStats}</p>
      )}
      {team.advantages.length > 0 && (
        <div className="mb-2">
          <p className="text-xs font-semibold text-emerald-400 mb-1">✅ Advantages</p>
          <ul className="space-y-0.5">
            {team.advantages.map((a, i) => (
              <li key={i} className="text-xs text-slate-300">• {a}</li>
            ))}
          </ul>
        </div>
      )}
      {team.disadvantages.length > 0 && (
        <div>
          <p className="text-xs font-semibold text-red-400 mb-1">⚠️ Disadvantages</p>
          <ul className="space-y-0.5">
            {team.disadvantages.map((d, i) => (
              <li key={i} className="text-xs text-slate-300">• {d}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}

function PropLine({ prop }) {
  const isOver = prop.direction === 'Over'
  return (
    <div className="bg-navy-900 rounded-xl p-3 border border-navy-600 flex items-start gap-3">
      <div className={`flex-shrink-0 w-12 h-12 rounded-xl flex flex-col items-center justify-center font-bold text-xs ${
        isOver ? 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30' : 'bg-blue-500/20 text-blue-400 border border-blue-500/30'
      }`}>
        <span className="text-base leading-none">{isOver ? '↑' : '↓'}</span>
        <span>{isOver ? 'OVER' : 'UNDER'}</span>
      </div>
      <div className="flex-1 min-w-0">
        <div className="flex items-baseline gap-2 flex-wrap">
          <span className="font-bold text-white text-sm">{prop.player}</span>
          {prop.team && <span className="text-xs text-slate-500">{prop.team}</span>}
        </div>
        <div className="flex items-center gap-2 mt-0.5">
          <span className="text-gold-400 font-bold text-sm">{prop.line}</span>
          <span className="text-slate-400 text-xs">{prop.stat}</span>
        </div>
        {prop.reasoning && (
          <p className="text-xs text-slate-400 mt-1 leading-relaxed">{prop.reasoning}</p>
        )}
      </div>
    </div>
  )
}

export default function PickCard({ pick, query }) {
  const [copied, setCopied] = useState(false)
  const confidence = pick.confidence || 7
  const confidenceWidth = `${confidence * 10}%`
  const riskStyle = RISK_STYLES[pick.riskRating] || RISK_STYLES.Medium
  const sportIcon = SPORT_ICONS[pick.sport] || '🏆'

  const handleShare = async () => {
    const text = `🎯 THE PICK: ${pick.mainPick.bet}\n📊 ${pick.matchup}\n🔥 Confidence: ${confidence}/10 (${CONFIDENCE_LABELS[confidence]})\n\nvia The Socials Picks`
    try {
      if (navigator.share) {
        await navigator.share({ title: 'My Pick', text })
      } else {
        await navigator.clipboard.writeText(text)
        setCopied(true)
        setTimeout(() => setCopied(false), 2000)
      }
    } catch {
      // user cancelled share
    }
  }

  return (
    <div className="card p-4 animate-slide-up">
      {/* Header */}
      <div className="flex items-start justify-between gap-2 mb-4">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="text-xl">{sportIcon}</span>
            <span className="badge bg-gold-500/15 text-gold-400 border border-gold-500/30">
              {pick.sport}
            </span>
          </div>
          <h2 className="text-lg font-black text-white leading-tight">{pick.matchup}</h2>
          {pick.gameContext && (
            <p className="text-xs text-slate-400 mt-0.5">{pick.gameContext}</p>
          )}
        </div>
        <button
          onClick={handleShare}
          className="flex-shrink-0 p-2.5 bg-navy-700 hover:bg-navy-600 rounded-xl border border-navy-600 text-slate-300 hover:text-white transition-all text-sm active:scale-95"
          title="Share pick"
        >
          {copied ? '✓' : '↗'}
        </button>
      </div>

      {/* Main Pick */}
      <div className="bg-gradient-to-r from-gold-500/15 to-gold-600/5 border border-gold-500/40 rounded-2xl p-4 mb-4">
        <div className="flex items-center gap-2 mb-1">
          <span className="text-xs font-bold text-gold-400 uppercase tracking-wider">{pick.mainPick.type}</span>
          <span className="text-xs text-slate-500">· THE PICK</span>
        </div>
        <p className="text-2xl font-black text-gold-400 leading-tight mb-2">{pick.mainPick.bet}</p>
        {pick.mainPick.reasoning && (
          <p className="text-sm text-slate-300 leading-relaxed">{pick.mainPick.reasoning}</p>
        )}
      </div>

      {/* Confidence */}
      <div className="mb-4">
        <div className="flex items-center justify-between mb-2">
          <span className="text-xs font-bold text-slate-400 uppercase tracking-wide">Confidence</span>
          <div className="flex items-center gap-2">
            <span className="text-sm font-bold text-white">{confidence}/10</span>
            <span className={`text-xs font-bold px-2 py-0.5 rounded-full ${
              confidence >= 9 ? 'bg-emerald-500/20 text-emerald-400' :
              confidence >= 7 ? 'bg-yellow-500/20 text-yellow-400' :
              'bg-orange-500/20 text-orange-400'
            }`}>
              {CONFIDENCE_LABELS[confidence]}
            </span>
          </div>
        </div>
        <div className="h-2.5 bg-navy-700 rounded-full overflow-hidden">
          <div
            className={`h-full rounded-full transition-all duration-700 ${CONFIDENCE_COLORS[confidence]}`}
            style={{ width: confidenceWidth }}
          />
        </div>
        <div className="flex justify-between mt-1">
          <span className="text-xs text-slate-600">Lean</span>
          <span className="text-xs text-slate-600">Good</span>
          <span className="text-xs text-slate-600">Strong</span>
          <span className="text-xs text-slate-600">Lock</span>
        </div>
      </div>

      {/* Key Factors */}
      {pick.keyFactors.length > 0 && (
        <div className="mb-4">
          <p className="text-xs font-bold text-slate-400 uppercase tracking-wide mb-2">Key Factors</p>
          <div className="flex flex-wrap gap-2">
            {pick.keyFactors.map((factor, i) => (
              <span key={i} className="badge bg-navy-700 text-slate-300 border border-navy-600 text-xs">
                {factor}
              </span>
            ))}
          </div>
        </div>
      )}

      {/* Risk */}
      <div className={`rounded-xl p-3 border ${riskStyle.bg} ${riskStyle.border} mb-2`}>
        <div className="flex items-center gap-2">
          <span>{riskStyle.icon}</span>
          <span className={`text-xs font-bold uppercase tracking-wide ${riskStyle.text}`}>
            {pick.riskRating} Risk
          </span>
        </div>
        {pick.riskExplanation && (
          <p className={`text-xs mt-1 ${riskStyle.text} opacity-80`}>{pick.riskExplanation}</p>
        )}
      </div>

      {/* Team Breakdown */}
      {(pick.teamBreakdown.team1.advantages.length > 0 || pick.teamBreakdown.team2.advantages.length > 0) && (
        <Section title="Team Breakdown" icon="📊">
          <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
            <TeamCard team={pick.teamBreakdown.team1} />
            <TeamCard team={pick.teamBreakdown.team2} />
          </div>
        </Section>
      )}

      {/* Line Analysis */}
      {pick.lineAnalysis && (
        <Section title="Line Analysis" icon="📈">
          <p className="text-sm text-slate-300 leading-relaxed">{pick.lineAnalysis}</p>
        </Section>
      )}

      {/* Commentator Breakdown */}
      {pick.commentatorBreakdown && (
        <Section title="The Breakdown" icon="🎙️">
          <div className="space-y-3">
            {pick.commentatorBreakdown.split('\n').filter(p => p.trim()).map((para, i) => (
              <p key={i} className="text-sm text-slate-300 leading-relaxed">{para}</p>
            ))}
          </div>
        </Section>
      )}

      {/* PrizePicks */}
      {pick.prizePicksLines.length > 0 && (
        <Section title="PrizePicks Props" icon="🎰">
          <div className="space-y-2">
            {pick.prizePicksLines.map((prop, i) => (
              <PropLine key={i} prop={prop} />
            ))}
          </div>
        </Section>
      )}

      {/* Prediction Market Odds */}
      <MarketOdds matchup={pick.matchup} />

      {/* Disclaimer */}
      <p className="text-xs text-slate-600 text-center mt-4 pt-4 border-t border-navy-700">
        ⚠️ {pick.disclaimer}
      </p>
    </div>
  )
}
