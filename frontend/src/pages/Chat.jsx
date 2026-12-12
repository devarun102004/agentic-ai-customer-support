
import { useState } from 'react'
import {
  Bot,
  Send,
  User,
  Paperclip,
  Plus,
  Headphones,
} from 'lucide-react'

function Chat() {
  const [message, setMessage] = useState('')

  const [messages, setMessages] = useState([
    {
      id: 1,
      sender: 'bot',
      text: 'Hello! Welcome to ShopEase Support. How can I help you today?',
      time: 'Just now',
    },
  ])

  const handleSend = (event) => {
    event.preventDefault()

    if (!message.trim()) return

    const newMessage = {
      id: Date.now(),
      sender: 'user',
      text: message,
      time: 'Just now',
    }

    setMessages((previousMessages) => [
      ...previousMessages,
      newMessage,
    ])

    setMessage('')
  }

  return (
    <main className="main-content chat-page">
      <header className="topbar">
        <div>
          <h1>AI Chat</h1>
          <p>Interact with your AI customer support assistant.</p>
        </div>
      </header>

      <section className="chat-content">
        <div className="chat-header">
          <div className="chat-agent">
            <div className="chat-agent-icon">
              <Bot size={24} />
            </div>

            <div>
              <h2>ShopEase AI Assistant</h2>
              <span>● Online</span>
            </div>
          </div>

          <button className="new-chat-button">
            <Plus size={17} />
            New Chat
          </button>
        </div>

        <div className="chat-messages">
          <div className="chat-date">Today</div>

          {messages.map((item) => (
            <div
              key={item.id}
              className={`message-row ${item.sender}`}
            >
              <div className="message-avatar">
                {item.sender === 'bot' ? (
                  <Bot size={19} />
                ) : (
                  <User size={19} />
                )}
              </div>

              <div className="message-bubble">
                <p>{item.text}</p>
                <span>{item.time}</span>
              </div>
            </div>
          ))}
        </div>

        <form className="chat-input-area" onSubmit={handleSend}>
          <button type="button" className="chat-attach-button">
            <Paperclip size={19} />
          </button>

          <input
            type="text"
            placeholder="Type your message..."
            value={message}
            onChange={(event) => setMessage(event.target.value)}
          />

          <button type="submit" className="chat-send-button">
            <Send size={19} />
          </button>
        </form>

        <p className="chat-disclaimer">
          <Headphones size={14} />
          ShopEase AI Support Assistant
        </p>
      </section>
    </main>
  )
}

export default Chat
