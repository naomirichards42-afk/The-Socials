import { useState } from 'react'

export default function SetupScreen({ onSave }) {
  const [key, setKey] = useState('')
  const [show, setShow] = useState(false)
  const [error, setError] = useState('')

  const handleSave = () => {
    const trimmed = key.trim()
    if (!trimmed.startsWith('sk-ant-')) {
      setError('Key must start with sk-ant-')
      return
    }
    setError('')
    onSave(trimmed)
  }

  return (
    <div className="min-h-screen bg-navy-950 flex flex-col items-center justify-center p-6">
      <div className="w-full max-w-sm">
        <div className="text-center mb-8">
          <div className="text-5xl mb-3">🎯</div>
          <h1 className="text-2xl font-black text-white mb-1">The Socials Picks</h1>
          <p className="text-slate-400 text-sm">Your personal AI sports analyst</p>
        </div>

        <div className="card p-5">
          <h2 className="text-base font-bold text-white mb-1">Connect Your API Key</h2>
          <p className="text-xs text-slate-400 mb-4 leading-relaxed">
            This app uses the Anthropic Claude API for analysis. Your key is stored only in your browser and never sent anywhere except Anthropic.
          </p>

          <div className="relative mb-3">
            <input
              type={show ? 'text' : 'password'}
              value={key}
              onChange={(e) => setKey(e.target.value)}
              placeholder="sk-ant-..."
              className="w-full bg-navy-900 border border-navy-600 focus:border-gold-500 rounded-xl px-4 py-3 text-white text-sm font-mono placeholder-slate-600 focus:outline-none pr-12"
            />
            <button
              type="button"
              onClick={() => setShow(s => !s)}
              className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-500 hover:text-white text-xs"
            >
              {show ? 'hide' : 'show'}
            </button>
          </div>

          {error && <p className="text-xs text-red-400 mb-3">{error}</p>}

          <button
            onClick={handleSave}
            disabled={!key.trim()}
            className="btn-primary w-full"
          >
            Start Analyzing →
          </button>

          <div className="mt-4 p-3 bg-navy-900 rounded-xl border border-navy-700">
            <p className="text-xs text-slate-400 leading-relaxed">
              <span className="text-gold-400 font-semibold">How to get a key:</span> Visit{' '}
              <span className="text-blue-400 font-mono text-xs">console.anthropic.com</span>, sign up, and create an API key under "API Keys".
            </p>
          </div>
        </div>

        <p className="text-xs text-slate-600 text-center mt-4">
          ⚠️ For personal use only. Gamble responsibly.
        </p>
      </div>
    </div>
  )
}
