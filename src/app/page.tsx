'use client'

import { useState, useEffect, useCallback, useRef, useTransition } from 'react'
import { useChat } from '@ai-sdk/react'
import { db, createChat, getChatMessages, saveMessage, deleteChat, updateChatTitle } from '../lib/db.js'
import { useRouter } from 'next/navigation'
import { useLiveQuery } from 'dexie-react-hooks'
import { SendHorizontal, MinusCircle } from 'lucide-react'
import ChatThread from '@/components/ChatThread'
import Sidebar from '@/components/Sidebar'
import '../styles/page.css'

export default function Chat() {
  const router = useRouter()
  const chatThreadRef = useRef<HTMLDivElement>(null)
  const hasInitialized = useRef(false)
  const activeChatIdRef = useRef<number | null>(null)
  const [, startTransition] = useTransition()

  const [currentChatId, setCurrentChatId] = useState<number | null>(null)

  const fetchedChats = useLiveQuery(() =>
    db.chats.orderBy('createdAt').reverse().toArray() as any,)

  const currentChat = useLiveQuery(
    () => (db.chats.get(Number(currentChatId)) as any), [currentChatId],
  )

  useEffect(() => {
    activeChatIdRef.current = currentChatId
  }, [currentChatId])

  const {
    messages,
    input,
    handleInputChange,
    handleSubmit,
    setMessages,
    isLoading,
  } = useChat({
    api: '/api/chat',
    onFinish: async (message) => {
      const chatId = activeChatIdRef.current
      if (chatId && message.role === 'assistant') {
        await saveMessage(chatId, message.role, message.content)
      }
    }
  })

  // Map isLoading to status for compatibility with ChatThread
  const status = isLoading ? 'submitted' : 'ready'

  const navigateToChat = useCallback(
    (chatId: number) => {
      router.push(`/?chatId=${chatId}`)
      setCurrentChatId(chatId)
    },
    [router],
  )

  const initializeNewChat = useCallback(async () => {
    await createChat('New Chat')
    const chats = await (db.chats.toArray() as any)
    const lastChat = chats[chats.length - 1]
    if (lastChat && lastChat.id) navigateToChat(lastChat.id)
  }, [navigateToChat])

  const generateTitle = async (message: string, chatId: number) => {
    try {
      const response = await fetch('/api/generate-title', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message })
      })

      if (!response.ok) throw new Error('Failed to generate title')

      const { title } = await response.json()
      if (title) {
        await updateChatTitle(chatId, title)
      }
    } catch (error) {
      console.error('Error generating title', error)
    }
  }
  

  // Initialize chat from URL on mount
  useEffect(() => {
    if (!fetchedChats || hasInitialized.current) return
    
    const chatId = new URLSearchParams(typeof window !== 'undefined' ? window.location.search : '').get('chatId')
    hasInitialized.current = true
    
    startTransition(() => {
      if (chatId) {
        setCurrentChatId(Number(chatId))
      } else if (fetchedChats.length > 0) {
        setCurrentChatId(fetchedChats[0].id!)
      }
    })
  }, [fetchedChats, startTransition])



  useEffect(() => {
    const loadChatMessages = async() => {
      try {
        if (!currentChatId) {
          setMessages([])
          return
        }

        const loadedMessages = await getChatMessages(currentChatId)
        setMessages(loadedMessages.map((msg: any) => ({
          id: String(msg.id),
          role: msg.role,
          content: msg.content
        })))
      } catch (error) {
        console.error('Failed to load messages', error)
      }
    }

    loadChatMessages()
  }, [currentChatId, setMessages])

  useEffect(() => {
    if (chatThreadRef.current && messages.length > 0) {
      chatThreadRef.current.scrollTop = chatThreadRef.current.scrollHeight
    }
  }, [messages, currentChatId])

  const handleChatSubmit = async (e: React.FormEvent) => {
    e.preventDefault()

    if (!input.trim()) return

    const currentInput = input
    let chatId = currentChatId

    if (!chatId) {
      chatId = await createChat('New Chat')
      activeChatIdRef.current = chatId
      navigateToChat(chatId)
    }

    const messages = await getChatMessages(chatId)
    const isFirstMessage = messages.length === 0

    // Save to database first
    await saveMessage(chatId,'user', currentInput)

    if(isFirstMessage) generateTitle(currentInput, chatId)

    // Then submit to API
    await handleSubmit(e)
  }

  const handleDeleteChat = useCallback(
    async () => {
      if (!currentChatId) return 

      if (window.confirm('Are you sure you want to delete this chat?')){
        await deleteChat(currentChatId)
        router.push('/')
        activeChatIdRef.current = null
        setCurrentChatId(null)
      }
    }, [currentChatId, router])

    if (!fetchedChats) {
      return <div className='loading-state'> Loading...</div>
    }
    return (
      <div className='chat-container'>
        <Sidebar
          fetchedChats={fetchedChats}
          currentChatId={currentChatId}
          setCurrentChatId={setCurrentChatId}
          initializeNewChat={initializeNewChat}
        />
        <div className='chat-main'>
          <div className='chat-header'>
            <div className='title-group'>
              <h1 className='chat-title'>{currentChat?.title || 'New Chat'}</h1>
              <button
                onClick={handleDeleteChat}
                className='delete-button'
                aria-label='Delete chat'
              >
                <MinusCircle className='delete-icon' strokeWidth={1.5} />
               </button>
              </div>
          </div>

          <ChatThread
            messages={messages}
            status={status}
            chatThreadRef={chatThreadRef}
          />
          <div className='input-area'>
            <form onSubmit={handleChatSubmit} className='input-form'>
              <input 
              value={input}
              placeholder='Message AI Assistant...'
              onChange={handleInputChange}
              disabled={isLoading}
              className='input-field'
              aria-label='Chat input'
              />
              <button
                type="submit"
                disabled={
                  !input.trim() || 
                  isLoading
                }
                className='submit-button'
                aria-label='Send message'>
                <SendHorizontal className='submit-icon' strokeWidth={1.5} />
                   </button>
            </form>
          </div>
        </div>
      </div>
    )
    }
