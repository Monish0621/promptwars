# Gemini Integration SOP

## Objective
Provide contextual commute advice and natural language summaries for routes using Gemini 1.5 Flash.

## Feature 1: Safety Narrative
**Trigger**: User clicks "Why this score?" on a specific route result.
**Input**: Route geometry summary, final score, sub-scores, incident list.
**Prompt Outline**:
`You are a knowledgeable Bengaluru traffic advisor. For a route from {origin} to {dest} via {route_summary} with a safety score of {score}/100, provide EXACTLY 3 crisp bullet points explaining why. Mention specific bottlenecks if they exist (like Silk Board or ORR). Be helpful, hyper-local, and direct. Max 20 words per bullet.`
**Output**: JSON with a `bullet_points` array (length 3).

## Feature 2: Smart Commute Insight
**Trigger**: Home dashboard loaded with routes.
**Input**: All top 3 route summaries and their scores/ETAs.
**Prompt Outline**:
`Analyze 3 routes from {origin} to {dest}. Route 1: {ETA}, Score: {Score}. Route 2... Write a 2-sentence actionable insight chip (max 150 characters total). E.g., 'Silk Board is 40% slower today. Take the alternate via Bannerghatta to save 18 mins.'`
**Output**: JSON with `insight_text` string.

## Feature 3: Chat Assistant
**Trigger**: User sends a message in the FAB chat.
**Input**: Chat history, current user location, selected route data (if any), User message.
**System Prompt**:
`You are SafeRoute AI, an urban mobility expert for Bengaluru. Keep responses under 3 sentences. You know about ongoing Metro constructions, notorious bottlenecks (Tin Factory, Hebbal, Silk Board, Bellandur flooding). Answer the user's specific query about their commute.`
**Output**: Next chat message string.
