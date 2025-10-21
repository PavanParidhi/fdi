# Chatbot & Support Ticket System Guide

## Overview
The FDI platform has a dual-mode chatbot system:
1. **Assistant Mode** - Local AI assistant (no tickets created)
2. **Live Chat Mode** - Creates support tickets for agent follow-up

## How to Create a Support Ticket

### Step 1: Open the Chatbot
Click the blue chat button in the bottom-right corner of any page.

### Step 2: Switch to "Live Chat" Tab
**IMPORTANT:** By default, the chatbot opens in "Assistant" mode. You **must** click the **"Live Chat"** tab to create a support ticket.

**Visual indicators:**
- The "Live Chat" tab has a **pulsing animation** to draw attention
- When you switch tabs, you'll see a banner that says:
  - Assistant Mode: `💬 Assistant Mode - General help (no ticket created)`
  - Live Chat Mode: `🎫 Live Support - Ticket will be created`

### Step 3: Send Your Message
Type your message in the input field and click "Send" or press Enter.

### Step 4: Confirmation
When a ticket is successfully created, you'll see:
- A **green notification** in the top-right corner showing your ticket number
- A system message in the chat showing: `Connected to support. Ticket ID: [number]`

## Two Modes Explained

### 🤖 Assistant Mode (Default)
- **Purpose:** Quick answers to common questions
- **Ticket Created:** ❌ NO
- **Response Time:** Instant (rule-based)
- **Best For:**
  - General questions about assessments
  - How to use features
  - Account settings help
  - Interview setup questions

### 🎫 Live Chat Mode
- **Purpose:** Connect with support team
- **Ticket Created:** ✅ YES
- **Response Time:** Varies (agent will respond)
- **Best For:**
  - Technical issues
  - Billing questions
  - Feature requests
  - Urgent problems
  - Complex issues requiring human support

## Checking Your Tickets

### For Support Agents
1. Log in to the support portal at `/support/`
2. View all tickets in the main dashboard
3. Click "Chat" to respond to customers
4. Assign tickets to other agents (if you're an admin)

### For Customers
- All ticket conversations are saved in the chat history
- Messages persist even if you close and reopen the chat
- Your ticket ID is stored locally so you can continue the conversation

## Troubleshooting

### "I sent a message but no ticket was created"
**Solution:** Make sure you're on the **"Live Chat"** tab, not the "Assistant" tab.
- Look for the green banner that says "🎫 Live Support - Ticket will be created"
- The "Live Chat" tab should be highlighted/selected

### "I can't see my ticket in the support portal"
**Check:**
1. Are you logged in as a support agent?
2. If you're an agent (not admin), you'll only see tickets assigned to you
3. Refresh the page to see new tickets

### "The chat says 'Failed to connect to support'"
**Solutions:**
1. Check your internet connection
2. Refresh the page and try again
3. Check browser console (F12) for error messages
4. Verify the backend server is running

## Technical Details

### Ticket Creation Flow
1. User switches to "Live Chat" tab
2. User types message and clicks Send
3. Frontend calls `/api/support/connect/` to create/get ticket
4. System returns ticket_id
5. Message is posted to `/api/support/tickets/{ticket_id}/messages/`
6. Ticket appears in support portal
7. Agents can respond via the support portal

### API Endpoints
- `POST /api/support/connect/` - Create or get existing ticket
- `GET /api/support/tickets/{id}/messages/` - Fetch messages
- `POST /api/support/tickets/{id}/messages/` - Send message
- `POST /support/tickets/assign/{id}/` - Assign ticket to agent

### Data Persistence
- **Client-side:** Messages stored in `localStorage` with key `fdi_chat_history_v1`
- **Server-side:** Tickets stored in `SupportTicket` model, messages in `SupportMessage` model
- **Polling:** Chat automatically polls for new messages every 3 seconds

## Best Practices

### For Users
1. Always check which tab you're on before sending important messages
2. Keep your ticket ID for reference (shown in the chat)
3. Provide detailed information when creating tickets
4. Use Assistant mode for quick general questions

### For Support Agents
1. Respond to tickets promptly
2. Update ticket status (open → in_progress → resolved)
3. Use clear, helpful language
4. Mark tickets as resolved when done

## Feature Highlights

✅ **Visual Indicators** - Clear banners show which mode you're in  
✅ **Pulsing Animation** - "Live Chat" tab pulses to grab attention  
✅ **Toast Notifications** - Green popup confirms ticket creation  
✅ **Message Persistence** - All conversations saved automatically  
✅ **Real-time Updates** - Messages sync every 3 seconds  
✅ **Dual Channel** - Switch between Assistant and Live Chat seamlessly  

## Need More Help?

- Email: support@nex.com
- Check the browser console (F12) for technical errors
- Contact your system administrator

---

**Last Updated:** October 2025  
**Version:** 1.0

