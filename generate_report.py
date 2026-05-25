from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Create a new Document
doc = Document()

# Add title
title = doc.add_heading('AI CHATBOT PROJECT - COMPREHENSIVE TECHNICAL REPORT', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Add date
date_para = doc.add_paragraph('Date: January 4, 2026')
date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Add line break
doc.add_paragraph()

# TABLE OF CONTENTS
doc.add_heading('TABLE OF CONTENTS', 1)
toc_items = [
    '1. Project Overview',
    '2. Technology Stack',
    '3. Project Architecture',
    '4. Detailed Component Breakdown',
    '5. Data Flow & How It Works',
    '6. Database Schema',
    '7. API Integration',
    '8. Dependencies & Imports',
    '9. Next.js Commands',
    '10. Setup & Installation',
    '11. Deployment Guide'
]
for item in toc_items:
    doc.add_paragraph(item, style='List Number')

doc.add_page_break()

# 1. PROJECT OVERVIEW
doc.add_heading('1. PROJECT OVERVIEW', 1)
overview_text = 'This is a modern AI-powered chatbot application built with Next.js 16.1.1 and React 19. The application allows users to have real-time conversations with an AI assistant named "Lexi" powered by GPT-4o. Key features include:\n\n• Real-time chat interface with streaming responses\n• Persistent chat history stored locally using Dexie (IndexedDB)\n• Multiple chat sessions management\n• Auto-generated chat titles using AI\n• Responsive mobile-friendly UI with Tailwind CSS\n• Azure OpenAI integration via GitHub Models API\n• Type-safe development with TypeScript\n• Server-side rendering with Next.js App Router'

doc.add_paragraph(overview_text)

# 2. TECHNOLOGY STACK
doc.add_heading('2. TECHNOLOGY STACK', 1)

table = doc.add_table(rows=1, cols=2)
table.style = 'Light Grid Accent 1'
header_cells = table.rows[0].cells
header_cells[0].text = 'Technology'
header_cells[1].text = 'Purpose'

tech_stack = [
    ('Next.js 16.1.1', 'Full-stack React framework with App Router'),
    ('React 19.2.3', 'UI library for building components'),
    ('TypeScript 5', 'Type-safe JavaScript development'),
    ('Tailwind CSS 4', 'Utility-first CSS framework'),
    ('Dexie 4.2.1', 'Browser IndexedDB wrapper for local storage'),
    ('AI SDK', 'Streaming AI responses and React hooks'),
    ('OpenAI (via Azure)', 'GPT-4o model for AI responses'),
    ('React Markdown 10.1.0', 'Markdown rendering for AI responses'),
    ('Lucide React 0.562.0', 'Icon library'),
    ('ESLint 9', 'Code linting'),
]

for tech, purpose in tech_stack:
    row_cells = table.add_row().cells
    row_cells[0].text = tech
    row_cells[1].text = purpose

# 3. PROJECT ARCHITECTURE
doc.add_heading('3. PROJECT ARCHITECTURE', 1)
doc.add_heading('Folder Structure', 2)
structure = '''
chatbot-using-nextjs/
├── src/
│   ├── app/
│   │   ├── page.tsx                 # Main chat interface
│   │   ├── layout.tsx               # Root layout
│   │   ├── globals.css              # Global styles
│   │   └── api/
│   │       ├── chat/route.js        # Chat API endpoint (Streaming)
│   │       ├── generate-title/route.js  # Title generation API
│   │       └── test/route.js        # Test endpoint
│   ├── components/
│   │   ├── ChatThread.jsx           # Chat messages display
│   │   └── Sidebar.jsx              # Chat history sidebar
│   ├── lib/
│   │   ├── db.js                    # Dexie database setup
│   │   └── db.d.ts                  # TypeScript definitions
│   └── styles/
│       ├── page.css                 # Main page styles
│       └── sidebar.css              # Sidebar styles
├── public/                           # Static assets
├── package.json                      # Dependencies
├── next.config.ts                    # Next.js configuration
├── tsconfig.json                     # TypeScript configuration
└── tailwind.config.ts                # Tailwind CSS config
'''
doc.add_paragraph(structure, style='Normal')

doc.add_page_break()

# 4. DETAILED COMPONENT BREAKDOWN
doc.add_heading('4. DETAILED COMPONENT BREAKDOWN', 1)

doc.add_heading('4.1 Page.tsx (Main Chat Component)', 2)
page_desc = '''Location: src/app/page.tsx
Type: Client Component ('use client')

Core Responsibilities:
• Manage chat state and messages
• Handle user input and message submission
• Load and display chat history
• Manage multiple chat sessions
• Generate AI titles for chats
• Scroll to latest messages

Key State Variables:
• currentChatId: Currently active chat ID (number | null)
• messages: Array of chat messages from useChat hook
• input: Current input text
• isLoading: Loading state during AI response

Key Functions:
• initializeNewChat(): Creates a new chat session
• handleChatSubmit(): Processes user message submission
• handleDeleteChat(): Deletes current chat
• navigateToChat(): Switches between chats
• generateTitle(): AI-generates chat title from first message
• loadChatMessages(): Loads messages for current chat'''

doc.add_paragraph(page_desc)

doc.add_heading('4.2 ChatThread.jsx (Message Display)', 2)
chat_thread = '''Location: src/components/ChatThread.jsx

Responsibilities:
• Display all chat messages
• Render user and AI messages differently
• Show typing indicator during AI response
• Support markdown rendering for AI responses
• Auto-scroll to new messages

Props:
• messages: Array of message objects
• status: Loading status ('ready' or 'submitted')
• chatThreadRef: Reference for auto-scrolling

Features:
• Avatar (User icon or AI label)
• Sender name (You or AI Assistant)
• Message content with Markdown support
• Different styling for user vs AI messages'''

doc.add_paragraph(chat_thread)

doc.add_heading('4.3 Sidebar.jsx (Chat History)', 2)
sidebar = '''Location: src/components/Sidebar.jsx

Responsibilities:
• Display list of all chats
• Allow switching between chats
• Create new chat button
• Delete chat functionality
• Mobile-responsive hamburger menu

Props:
• fetchedChats: Array of all chat sessions
• currentChatId: ID of active chat
• setCurrentChatId: Function to change active chat
• initializeNewChat: Function to create new chat

Features:
• Responsive design with mobile overlay
• Highlights current chat in list
• Dynamically updates chat titles
• Smooth transitions and animations'''

doc.add_paragraph(sidebar)

doc.add_page_break()

# 5. DATA FLOW
doc.add_heading('5. DATA FLOW & HOW IT WORKS', 1)

doc.add_heading('5.1 User Message Flow', 2)
user_flow = '''Step 1: User Types Message
- Text input in input field
- onChange handler updates state via handleInputChange

Step 2: User Presses Send
- handleChatSubmit() is triggered
- Validates input (not empty, currentChatId exists)

Step 3: Save User Message
- saveMessage() stores message in IndexedDB with role: 'user'
- First message triggers AI title generation

Step 4: Send to AI
- handleSubmit() sends to /api/chat endpoint
- Messages array passed as JSON

Step 5: Stream AI Response
- API returns streaming response (text/event-stream)
- useChat hook progressively builds AI message

Step 6: Save AI Response
- onFinish callback saves AI message to IndexedDB
- Messages state updates reactively

Step 7: Display in UI
- ChatThread renders new message
- Auto-scrolls to bottom
- Markdown formatting applied if needed'''

doc.add_paragraph(user_flow)

doc.add_heading('5.2 Chat Session Management', 2)
session_flow = '''Creating New Chat:
1. User clicks New Chat button
2. createChat() adds to 'chats' table in Dexie
3. useLiveQuery automatically updates fetchedChats
4. navigateToChat() sets the new chat as active
5. URL updates with ?chatId parameter

Switching Chats:
1. User clicks chat in sidebar
2. navigateToChat(chatId) called
3. URL updates with new chatId
4. useEffect detects chatId change
5. loadChatMessages() fetches messages from IndexedDB
6. UI displays messages for selected chat

Auto-Title Generation:
1. First message triggers generateTitle()
2. First user message sent to /api/generate-title
3. AI generates concise title
4. updateChatTitle() saves title to Dexie
5. Sidebar updates automatically via useLiveQuery'''

doc.add_paragraph(session_flow)

# 6. DATABASE SCHEMA
doc.add_heading('6. DATABASE SCHEMA (Dexie IndexedDB)', 1)

db_schema = '''Database Name: chatApp

Table 1: chats
Columns:
• id (++id): Auto-incrementing primary key
• title: Chat session title
• createdAt: ISO timestamp of creation

Indexes:
• ++id (primary key)
• title
• createdAt

Table 2: messages
Columns:
• id (++id): Auto-incrementing primary key
• chatId: Foreign key to chats table
• role: 'user' or 'assistant'
• content: Message text content
• createdAt: ISO timestamp

Indexes:
• ++id (primary key)
• chatId (for filtering messages by chat)
• role
• content
• createdAt (for sorting)'''

doc.add_paragraph(db_schema)

# 7. API INTEGRATION
doc.add_heading('7. API INTEGRATION', 1)

doc.add_heading('7.1 /api/chat (Main Chat Endpoint)', 2)
api_chat = '''Location: src/app/api/chat/route.js
Method: POST
Content-Type: application/json

Configuration:
• Model: gpt-4o (via Azure OpenAI)
• Base URL: https://models.inference.ai.azure.com
• Auth: process.env.GITHUB_TOKEN
• Max Duration: 30 seconds
• System Prompt: "You are a helpful assistant named Lexi."

Request Body:
{
  "messages": [
    { "role": "user", "content": "message text" },
    { "role": "assistant", "content": "response" }
  ]
}

Response:
• Server-Sent Events (SSE) Stream
• Streams tokens in real-time
• Format: "data: {json}"

Authentication:
• Uses GitHub Personal Access Token
• Requires GITHUB_TOKEN environment variable
• Grants access to Azure OpenAI models'''

doc.add_paragraph(api_chat)

doc.add_heading('7.2 /api/generate-title', 2)
api_title = '''Location: src/app/api/generate-title/route.js
Method: POST

Request Body:
{
  "message": "First user message text"
}

Purpose:
• Generates concise chat title from first message
• Runs only on first message of conversation
• AI generates relevant title

Response:
{
  "title": "Generated chat title"
}'''

doc.add_paragraph(api_title)

doc.add_page_break()

# 8. DEPENDENCIES & IMPORTS
doc.add_heading('8. DEPENDENCIES & IMPORTS', 1)

doc.add_heading('8.1 Production Dependencies', 2)
deps_table = doc.add_table(rows=1, cols=3)
deps_table.style = 'Light Grid Accent 1'
header_cells = deps_table.rows[0].cells
header_cells[0].text = 'Package'
header_cells[1].text = 'Version'
header_cells[2].text = 'Description'

dependencies = [
    ('@ai-sdk/openai', '^0.0.50', 'OpenAI integration'),
    ('ai', '^3', 'Vercel AI SDK for streaming'),
    ('dexie', '^4.2.1', 'IndexedDB wrapper'),
    ('dexie-react-hooks', '^4.2.0', 'React hooks for Dexie'),
    ('lucide-react', '^0.562.0', 'Icon components'),
    ('next', '16.1.1', 'React framework'),
    ('react', '19.2.3', 'UI library'),
    ('react-dom', '19.2.3', 'React DOM renderer'),
    ('react-markdown', '^10.1.0', 'Markdown rendering'),
]

for pkg, version, desc in dependencies:
    row_cells = deps_table.add_row().cells
    row_cells[0].text = pkg
    row_cells[1].text = version
    row_cells[2].text = desc

doc.add_heading('8.2 Development Dependencies', 2)
dev_deps = '''@tailwindcss/postcss: ^4 - Tailwind CSS post-processor
@types/node: ^20 - Node.js type definitions
@types/react: ^19 - React type definitions
@types/react-dom: ^19 - React DOM type definitions
eslint: ^9 - JavaScript linter
eslint-config-next: 16.1.1 - Next.js ESLint rules
tailwindcss: ^4 - CSS framework
typescript: ^5 - TypeScript compiler'''

doc.add_paragraph(dev_deps)

doc.add_heading('8.3 Key Imports by File', 2)
imports_info = '''Page.tsx:
• React: useState, useEffect, useCallback, useRef, useTransition
• @ai-sdk/react: useChat hook
• next/navigation: useRouter
• dexie-react-hooks: useLiveQuery
• Database functions from ../lib/db.js
• Components from @/components/

ChatThread.jsx:
• lucide-react: User icon
• react-markdown: ReactMarkdown

Sidebar.jsx:
• next/link: Link component
• lucide-react: PenLine, Menu icons

Database (db.js):
• dexie: Database constructor

API Routes:
• @ai-sdk/openai: createOpenAI
• ai: streamText function'''

doc.add_paragraph(imports_info)

# 9. NEXT.JS COMMANDS
doc.add_heading('9. NEXT.JS COMMANDS & NPM SCRIPTS', 1)

commands_table = doc.add_table(rows=1, cols=3)
commands_table.style = 'Light Grid Accent 1'
header_cells = commands_table.rows[0].cells
header_cells[0].text = 'Command'
header_cells[1].text = 'npm Script'
header_cells[2].text = 'Description'

commands = [
    ('Dev Server', 'npm run dev', 'Starts on http://localhost:3000 with hot reload'),
    ('Build', 'npm run build', 'Creates optimized production build'),
    ('Production', 'npm start', 'Runs production build'),
    ('Linting', 'npm run lint', 'Runs ESLint for code quality'),
]

for cmd, script, desc in commands:
    row_cells = commands_table.add_row().cells
    row_cells[0].text = cmd
    row_cells[1].text = script
    row_cells[2].text = desc

doc.add_heading('Next.js Features Used:', 2)
features = '''App Router (src/app/):
• Next.js 13+ file-based routing
• api/ folder for serverless functions

API Routes:
• src/app/api/[route]/route.js
• Support POST, GET methods
• Return JSON or streams

useRouter Hook:
• Navigate programmatically
• Push routes with query parameters

'use client' Directive:
• Enable React hooks
• Client-side interactivity

Server Components:
• Default in App Router
• Better performance

Streaming:
• toDataStreamResponse() for SSE
• Real-time AI responses'''

doc.add_paragraph(features)

doc.add_page_break()

# 10. SETUP & INSTALLATION
doc.add_heading('10. SETUP & INSTALLATION', 1)

setup = '''Prerequisites:
• Node.js 18+
• npm or yarn
• GitHub Personal Access Token

Installation Steps:

1. Navigate to project directory

2. Install dependencies:
   npm install

3. Create .env.local in root directory:
   GITHUB_TOKEN=your_github_token_here

4. Start development server:
   npm run dev

5. Open browser to http://localhost:3000

Getting GitHub Token:
1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Create new token with 'ai models' scope
3. Copy token to .env.local

Build for Production:
1. npm run build
2. npm start

TypeScript Configuration:
• Strict mode enabled
• Configured for Next.js and React 19
• ESLint rules for type safety
• forceConsistentCasingInFileNames: true'''

doc.add_paragraph(setup)

# 11. DEPLOYMENT
doc.add_heading('11. DEPLOYMENT TO VERCEL', 1)

deployment = '''Vercel Deployment (Recommended):

Option 1: Via GitHub
1. Push code to GitHub repository
2. Go to vercel.com
3. Click "New Project" → Select GitHub repo
4. Vercel auto-detects Next.js
5. Add environment variables (GITHUB_TOKEN)
6. Click Deploy

Option 2: Via Vercel CLI
1. Install: npm install -g vercel
2. Login: vercel login
3. Deploy: vercel

Key Points:
• IndexedDB (Dexie) stores data locally in browser
• No backend database needed
• Each user has isolated chat history
• API routes handle AI communication
• GITHUB_TOKEN must be set in Vercel

Setting Environment Variables:
1. Go to Project Settings → Environment Variables
2. Add GITHUB_TOKEN with your token value
3. Apply to Production and Preview

Performance Optimizations:
• Next.js automatic code splitting
• Image optimization
• CSS minification
• JavaScript bundling
• API route streaming
• React 19 improvements
• TypeScript strict mode

Monitoring:
• Vercel Dashboard shows deployment status
• View logs: vercel logs
• Real-time analytics in dashboard'''

doc.add_paragraph(deployment)

# Quick Reference
doc.add_page_break()
doc.add_heading('QUICK REFERENCE', 1)

quick_ref = '''Key Concepts:

1. useChat Hook:
   • Manages message state and sending
   • Handles streaming responses
   • From @ai-sdk/react library

2. Dexie Database:
   • Browser-side IndexedDB wrapper
   • No server database needed
   • Data persists locally
   • Real-time reactive updates

3. Streaming API:
   • Server sends text chunks in real-time
   • toDataStreamResponse() creates stream
   • Client receives partial responses
   • Better UX than waiting

4. Environment Variables:
   • GITHUB_TOKEN in .env.local
   • Used for Azure OpenAI auth
   • Set in Vercel for production

5. Type Safety:
   • TypeScript throughout
   • Strict mode enabled
   • Full type checking
   • Better IDE support

Troubleshooting:

Issue: "GITHUB_TOKEN not found"
→ Check .env.local file exists and contains valid token

Issue: Messages not persisting
→ Check browser IndexedDB in DevTools

Issue: AI responses not streaming
→ Verify /api/chat endpoint, check Network tab

Issue: Build errors about 'any' type
→ ESLint configured to allow necessary 'any' usage

Issue: Deployment fails
→ Ensure GITHUB_TOKEN is set in Vercel Environment Variables

How It Works Summary:

1. User types message in input
2. Press send button
3. Message saved to IndexedDB
4. Message sent to /api/chat
5. AI endpoint streams response
6. Response displayed in real-time
7. Response saved to IndexedDB
8. Chat history persists
9. Can switch between multiple chats
10. AI titles auto-generated'''

doc.add_paragraph(quick_ref)

# Save document
doc.save('C:\\Users\\infinix\\Desktop\\Chatbot_Project_Report.docx')
print('Document created successfully at: C:\\Users\\infinix\\Desktop\\Chatbot_Project_Report.docx')
