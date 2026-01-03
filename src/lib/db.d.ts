import Dexie, { Table } from 'dexie'

export interface Chat {
  id?: number
  title: string
  createdAt: string
}

export interface Message {
  id?: number
  chatId: number
  role: string
  content: string
  createdAt: string
}

export class ChatDatabase extends Dexie {
  chats!: Table<Chat>
  messages!: Table<Message>
  
  constructor() {
    super('chatApp')
    this.version(1).stores({
      chats: '++id, title,createdAt',
      messages: '++id , chatId, role,content,createdAt'
    })
  }
}

export declare const db: ChatDatabase

export declare function createChat(title?: string): Promise<number>
export declare function getChat(id: number): Promise<Chat | undefined>
export declare function getChatMessages(chatId: number): Promise<Message[]>
export declare function saveMessage(chatId: number, role: string, content: string): Promise<Message>
export declare function updateChatTitle(chatId: number, title: string): Promise<void>
export declare function deleteChat(chatId: number): Promise<void>
