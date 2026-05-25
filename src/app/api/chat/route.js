import { google } from '@ai-sdk/google'
import {streamText} from 'ai'

export const maxDuration = 30

export async function POST(req)
{
    try {
        const {messages} = await req.json()

        if (!process.env.GOOGLE_GENERATIVE_AI_API_KEY) {
            return new Response(JSON.stringify({ error: 'GOOGLE_GENERATIVE_AI_API_KEY not configured' }), { 
                status: 500,
                headers: { 'Content-Type': 'application/json' }
            })
        }

        const result = await streamText({
            model: google('gemini-2.5-flash'),
            system: 'You are a helpful assistant named Lexi.' , 
            messages,
        })

        return result.toDataStreamResponse()
    } catch (error) {
        console.error('Chat API error:', error)
        return new Response(JSON.stringify({ error: 'Failed to process chat' }), { 
            status: 500,
            headers: { 'Content-Type': 'application/json' }
        })
    }
}