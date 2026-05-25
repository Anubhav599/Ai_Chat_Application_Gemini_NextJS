import { google } from "@ai-sdk/google";
import { generateText } from "ai";
import { NextResponse } from "next/server";

export const runtime = "edge";

export async function GET() {
  try {
    const { text } = await generateText({
      model: google("gemini-2.5-flash"),
      system: 'You are a helpful AI assistant named "Ella".',
      prompt: "Give a brief 2-sentence introduction of yourself",
    });
    return NextResponse.json({
      message: text,
    });
  } catch (error) {
    console.error("Error in test route:", error);
    return NextResponse.json(
      {
        error: "An error occurred",
        details: error instanceof Error ? error.message : String(error),
      },
      { status: 500 }
    );
  }
}
