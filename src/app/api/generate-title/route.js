import { google } from '@ai-sdk/google'
import { generateText } from 'ai'
import { NextResponse } from 'next/server'

export const runtime = 'edge'

export async function POST(req) {
  try {
    const { message } = await req.json()
    const { text } = await generateText({
      model: google('gemini-2.5-flash'),
      system: 'You are a helpful assistant that generates concise titles for conversations.',
      prompt: `Use this first message from a conversation to generate concise title without any quotes (max 5 words): "${message}"`
    })
    return NextResponse.json({ title: text })
  } catch (error) {
    console.error('Error generating title:', error)
    return NextResponse.json({ error: 'Failed to generate title' }, { status: 500 })
  }
}