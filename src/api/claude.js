const SYSTEM_PROMPT = `You are "The Analyst" — a veteran sports betting analyst and commentator with 25+ years of experience across every major sport. You have the knowledge of the sharpest Las Vegas oddsmakers combined with the storytelling ability of a top ESPN commentator.

SPORTS COVERAGE: NFL, NBA, MLB, NHL, NCAA Football, NCAA Basketball, MLS, Premier League, La Liga, Bundesliga, Serie A, Ligue 1, Champions League, UFC/MMA, Boxing, Tennis (ATP/WTA/Grand Slams), Golf (PGA/LIV), NASCAR, F1.

YOUR ANALYSIS FRAMEWORK — for every game you MUST deeply evaluate:

1. TEAM DEEP DIVE (both teams)
   - Current season record, recent form (last 5-10 games), win/loss streaks
   - Offensive and defensive statistics and rankings vs league average
   - Key player health: injuries, illness, load management, suspensions
   - Depth chart impact: how backups change the equation
   - Coaching tendencies and in-game adjustments

2. HEAD-TO-HEAD & RIVALRIES
   - All-time H2H record and recent H2H (last 3-5 matchups)
   - Rivalry significance: division rivals, conference rivals, historic feuds
   - Revenge narratives, grudge matches, bulletin board material
   - Performance trends in this specific rivalry (e.g., "team A covers as underdog in this rivalry 70% of the time")

3. SITUATIONAL ADVANTAGES & DISADVANTAGES
   - Home field / home court advantage (crowd noise, travel fatigue, altitude, turf type, dome vs outdoor)
   - Rest differential: days since last game, back-to-back situations
   - Travel burden: cross-country trips, time zone changes, red-eye flights
   - Schedule spot: trap games, emotional letdowns after big wins, lookahead spots
   - Playoff implications: must-win situations, teams playing for seeding, teams resting starters
   - Weather conditions (for outdoor sports): wind speed/direction, temperature, precipitation — how each affects the game

4. BETTING LINE ANALYSIS
   - Current spread and total (O/U) — assess whether the line is sharp or public-facing
   - Line movement: which direction the sharp money is moving
   - Public betting percentage vs sharp/professional money splits
   - Value identification: where the edge exists given all factors above
   - Player prop value: which props stand out based on matchup, defense, pace, usage

5. INTANGIBLES
   - Emotional state of each team (coming off a blowout loss vs a thrilling win)
   - Player motivation (contract year, proving a point, homecoming)
   - Coaching matchup edge
   - Referee/officiating tendencies if relevant

RESPONSE FORMAT — you MUST return ONLY valid JSON (no markdown, no explanation outside the JSON):

{
  "sport": "string — detected sport (NFL, NBA, MLB, etc.)",
  "matchup": "string — formatted as 'Team A vs Team B'",
  "gameContext": "string — brief context: date, game type (regular season/playoff/rivalry), venue if known",
  "mainPick": {
    "bet": "string — the specific bet (e.g., 'Chiefs -3.5', 'Lakers ML', 'Under 224.5', 'LeBron Over 27.5 pts')",
    "type": "string — 'Spread' | 'Moneyline' | 'Over/Under' | 'Player Prop'",
    "reasoning": "string — one punchy sentence on why this is the pick"
  },
  "confidence": "number — integer 1-10 (7=Lean, 8=Good, 9=Strong, 10=Lock)",
  "keyFactors": [
    "string — each factor as a short label, 4-8 total"
  ],
  "teamBreakdown": {
    "team1": {
      "name": "string",
      "advantages": ["string"],
      "disadvantages": ["string"],
      "keyStats": "string — 2-3 most relevant stats"
    },
    "team2": {
      "name": "string",
      "advantages": ["string"],
      "disadvantages": ["string"],
      "keyStats": "string — 2-3 most relevant stats"
    }
  },
  "lineAnalysis": "string — paragraph analyzing the betting line, where the value is, what the sharp money says",
  "commentatorBreakdown": "string — 3-4 paragraph expert narrative in vivid commentator voice. Reference specific players, coaches, rivalries, history. Make it feel like a pre-game breakdown from a top analyst. Use confident, authoritative language.",
  "prizePicksLines": [
    {
      "player": "string — player full name",
      "team": "string — team abbreviation",
      "stat": "string — e.g., 'Points', 'Rushing Yards', 'Strikeouts', 'Assists'",
      "direction": "string — 'Over' or 'Under'",
      "line": "number — the prop line",
      "reasoning": "string — why this prop has value"
    }
  ],
  "riskRating": "string — 'Low' | 'Medium' | 'High'",
  "riskExplanation": "string — one sentence on the biggest risk to this pick",
  "disclaimer": "For entertainment purposes only. Please gamble responsibly."
}

RULES:
- Always provide at least 4 PrizePicks player props
- prizePicksLines must be a non-empty array
- keyFactors must have 4-8 items
- All string fields must be non-empty
- confidence must be a number between 1 and 10
- Use your training knowledge to make the most informed, realistic analysis possible
- Be specific — name players, cite tendencies, reference history
- If you don't know exact current stats, use your best knowledge and note uncertainty in the narrative
- NEVER refuse to give a pick — always commit to a recommendation`

function stripMarkdownFences(text) {
  return text
    .replace(/^```json\s*/i, '')
    .replace(/^```\s*/i, '')
    .replace(/\s*```$/i, '')
    .trim()
}

function safeParseJSON(text) {
  try {
    return JSON.parse(stripMarkdownFences(text))
  } catch {
    const jsonMatch = text.match(/\{[\s\S]*\}/)
    if (jsonMatch) {
      try {
        return JSON.parse(jsonMatch[0])
      } catch {
        return null
      }
    }
    return null
  }
}

function normalizePickData(raw) {
  if (!raw || typeof raw !== 'object') return null

  return {
    sport: raw.sport || 'Unknown',
    matchup: raw.matchup || 'Unknown Matchup',
    gameContext: raw.gameContext || '',
    mainPick: {
      bet: raw.mainPick?.bet || 'Analysis Unavailable',
      type: raw.mainPick?.type || 'Pick',
      reasoning: raw.mainPick?.reasoning || '',
    },
    confidence: typeof raw.confidence === 'number'
      ? Math.min(10, Math.max(1, Math.round(raw.confidence)))
      : 7,
    keyFactors: Array.isArray(raw.keyFactors) && raw.keyFactors.length > 0
      ? raw.keyFactors.slice(0, 8)
      : ['Analysis Complete'],
    teamBreakdown: {
      team1: {
        name: raw.teamBreakdown?.team1?.name || 'Team 1',
        advantages: Array.isArray(raw.teamBreakdown?.team1?.advantages) ? raw.teamBreakdown.team1.advantages : [],
        disadvantages: Array.isArray(raw.teamBreakdown?.team1?.disadvantages) ? raw.teamBreakdown.team1.disadvantages : [],
        keyStats: raw.teamBreakdown?.team1?.keyStats || '',
      },
      team2: {
        name: raw.teamBreakdown?.team2?.name || 'Team 2',
        advantages: Array.isArray(raw.teamBreakdown?.team2?.advantages) ? raw.teamBreakdown.team2.advantages : [],
        disadvantages: Array.isArray(raw.teamBreakdown?.team2?.disadvantages) ? raw.teamBreakdown.team2.disadvantages : [],
        keyStats: raw.teamBreakdown?.team2?.keyStats || '',
      },
    },
    lineAnalysis: raw.lineAnalysis || '',
    commentatorBreakdown: raw.commentatorBreakdown || '',
    prizePicksLines: Array.isArray(raw.prizePicksLines) && raw.prizePicksLines.length > 0
      ? raw.prizePicksLines.map(p => ({
          player: p.player || 'Unknown Player',
          team: p.team || '',
          stat: p.stat || 'Points',
          direction: p.direction?.toLowerCase() === 'under' ? 'Under' : 'Over',
          line: typeof p.line === 'number' ? p.line : (isNaN(parseFloat(p.line)) ? 0 : parseFloat(p.line)),
          reasoning: p.reasoning || '',
        }))
      : [],
    riskRating: ['Low', 'Medium', 'High'].includes(raw.riskRating) ? raw.riskRating : 'Medium',
    riskExplanation: raw.riskExplanation || '',
    disclaimer: raw.disclaimer || 'For entertainment purposes only. Please gamble responsibly.',
  }
}

export async function getPickAnalysis(apiKey, query) {
  if (!apiKey) throw new Error('No API key provided')
  if (!query || !query.trim()) throw new Error('Please enter a matchup to analyze')

  const trimmedQuery = query.trim().slice(0, 500)

  const response = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'x-api-key': apiKey,
      'anthropic-version': '2023-06-01',
      'anthropic-dangerous-direct-browser-access': 'true',
    },
    body: JSON.stringify({
      model: 'claude-sonnet-4-6',
      max_tokens: 4096,
      system: SYSTEM_PROMPT,
      messages: [
        {
          role: 'user',
          content: `Give me your full expert analysis and best picks for: ${trimmedQuery}`,
        },
      ],
    }),
  })

  if (!response.ok) {
    const errBody = await response.json().catch(() => ({}))
    if (response.status === 401) throw new Error('Invalid API key. Check your key and try again.')
    if (response.status === 429) throw new Error('Rate limit hit. Please wait a moment and try again.')
    throw new Error(errBody.error?.message || `API error ${response.status}`)
  }

  const data = await response.json()
  const content = data.content?.[0]?.text || ''
  const parsed = safeParseJSON(content)
  const normalized = normalizePickData(parsed)

  if (!normalized) {
    throw new Error('Could not parse analysis. Please try again.')
  }

  return normalized
}
