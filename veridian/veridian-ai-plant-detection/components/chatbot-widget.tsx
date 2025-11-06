'use client'

import { useState } from 'react'

export default function ChatbotWidget() {
  const [isOpen, setIsOpen] = useState(false)
  const [messages, setMessages] = useState([
    { text: 'Hi! Ask me about plant care, diseases, or identification! 🌿', isUser: false }
  ])
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)

  const API_KEY = 'AIzaSyCLFizylXMPkSNnkU8_dehGQEtIDRIRT4U'

  const sendToGemini = async (message: string) => {
    try {
      const response = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=${API_KEY}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          contents: [{ parts: [{ text: `You are a plant care expert. Answer this question: ${message}` }] }],
          generationConfig: { temperature: 0.7, maxOutputTokens: 500 }
        })
      })
      const data = await response.json()
      return data.candidates[0].content.parts[0].text
    } catch (error) {
      return "Sorry, I'm having trouble right now. Please try again."
    }
  }

  const sendMessage = async () => {
    if (!input.trim()) return

    const userMessage = input.trim()
    setMessages(prev => [...prev, { text: userMessage, isUser: true }])
    setInput('')
    setIsLoading(true)

    const response = await sendToGemini(userMessage)
    setMessages(prev => [...prev, { text: response, isUser: false }])
    setIsLoading(false)
  }

  return (
    <div className="fixed bottom-5 right-5 z-50">
      {isOpen && (
        <div className="mb-3 w-80 h-96 bg-white rounded-lg shadow-xl border">
          <div className="bg-green-500 text-white p-3 rounded-t-lg text-center">
            <h3 className="font-semibold">🌱 Plant Assistant</h3>
          </div>
          
          <div className="h-64 p-3 overflow-y-auto">
            {messages.map((msg, idx) => (
              <div key={idx} className={`mb-2 p-2 rounded-lg max-w-[85%] ${
                msg.isUser 
                  ? 'bg-blue-500 text-white ml-auto' 
                  : 'bg-gray-100 text-gray-800'
              }`}>
                {msg.text}
              </div>
            ))}
            {isLoading && (
              <div className="bg-gray-100 text-gray-800 p-2 rounded-lg max-w-[85%]">
                Thinking...
              </div>
            )}
          </div>
          
          <div className="p-3 border-t flex gap-2">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
              placeholder="Ask about plants..."
              className="flex-1 px-3 py-2 border rounded-full outline-none"
            />
            <button
              onClick={sendMessage}
              className="px-4 py-2 bg-green-500 text-white rounded-full hover:bg-green-600"
            >
              Send
            </button>
          </div>
        </div>
      )}
      
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="w-14 h-14 bg-green-500 text-white rounded-full shadow-lg hover:bg-green-600 flex items-center justify-center text-xl"
      >
        💬
      </button>
    </div>
  )
}