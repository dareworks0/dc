# 🚀 Quick Start Guide - Interview Bot

## ⚡ Fast Setup (5 Minutes)

### Prerequisites Check
```bash
# Check Python version (need 3.7+)
python --version
# or
python3 --version

# Check pip
pip --version
```

### Installation Steps

#### 1. Install Required Packages
```bash
# Windows
pip install grpcio grpcio-tools protobuf

# Linux/Mac
pip3 install grpcio grpcio-tools protobuf

# If you get permission errors (Linux/Mac):
pip3 install grpcio grpcio-tools protobuf --break-system-packages
```

#### 2. Download Project Files
Make sure you have these files in the same folder:
- ✅ `interview.proto`
- ✅ `interview_pb2.py`
- ✅ `interview_pb2_grpc.py`
- ✅ `interview_server.py`
- ✅ `interview_client.py`

#### 3. Run the Application

**Terminal 1 (Start Server):**
```bash
python interview_server.py
```

**Wait for this message:**
```
✅ Server ready! Waiting for client connections...
```

**Terminal 2 (Start Client):**
```bash
python interview_client.py
```

**You'll see a menu:**
```
Available RPC Methods:
  1. AskQuestion (Unary RPC)
  2. GetDetailedAnswer (Server Streaming)
  3. SubmitMultipleAnswers (Client Streaming)
  4. ConductInterview (Bidirectional Streaming)
  5. GetQuestionsByDifficulty (Server Streaming)
  6. EvaluateInterview (Client Streaming)
  7. GetInterviewTips (Server Streaming)
  8. Run ALL tests
  0. Exit

👉 Enter your choice (0-8):
```

#### 4. Test the Application

**For Quick Demo:**
- Type `8` and press Enter
- This runs all 7 RPC methods automatically
- Watch the client and server terminals for output

**For Interactive Testing:**
- Type `1` to `7` to test individual methods
- Follow the on-screen prompts

---

## 🎯 What Each Option Does

### Option 1: AskQuestion (Unary)
**What it does:** Simple question and answer  
**Example:** Interviewer asks "What is OOP?" → Get one answer  
**Time:** ~2 seconds

### Option 2: GetDetailedAnswer (Server Streaming)
**What it does:** Get detailed answer in multiple parts  
**Example:** Ask complex question → Receive 5 answer parts  
**Time:** ~12 seconds

### Option 3: SubmitMultipleAnswers (Client Streaming)
**What it does:** Submit multiple answers, get feedback  
**Example:** Submit 5 answers → Receive overall evaluation  
**Time:** ~8 seconds

### Option 4: ConductInterview (Bidirectional)
**What it does:** Real-time conversation  
**Example:** Back-and-forth messages between interviewer and interviewee  
**Time:** ~15 seconds

### Option 5: GetQuestionsByDifficulty (Server Streaming)
**What it does:** Get filtered questions  
**Example:** Request "5 Medium Technical questions" → Receive them  
**Time:** ~7 seconds

### Option 6: EvaluateInterview (Client Streaming)
**What it does:** Submit complete interview for evaluation  
**Example:** Send 4 Q&A pairs → Get evaluation report with scores  
**Time:** ~10 seconds

### Option 7: GetInterviewTips (Server Streaming)
**What it does:** Get interview preparation tips  
**Example:** Request "5 technical tips" → Receive them  
**Time:** ~7 seconds

### Option 8: Run ALL Tests
**What it does:** Runs all 7 methods sequentially  
**Time:** ~60 seconds

---

## 🔧 Troubleshooting

### Error: "Module not found: grpc"
**Solution:**
```bash
pip install grpcio grpcio-tools protobuf
```

### Error: "Connection refused"
**Problem:** Server not running  
**Solution:** Start server first in Terminal 1

### Error: "Address already in use"
**Problem:** Port 50051 is occupied  
**Solution:** 
1. Close previous server instance
2. Or kill process:
```bash
# Linux/Mac
lsof -ti:50051 | xargs kill -9

# Windows
netstat -ano | findstr :50051
taskkill /PID [PID_NUMBER] /F
```

### Error: "Permission denied" (Linux)
**Solution:**
```bash
pip3 install grpcio grpcio-tools protobuf --break-system-packages
```

---

## 📊 Expected Output Examples

### Server Terminal (when running):
```
============================================================
🚀 STARTING INTERVIEW BOT SERVER
============================================================
📡 Server listening on: localhost:50051
✅ Server ready! Waiting for client connections...

============================================================
📝 UNARY RPC: AskQuestion Request Received
============================================================
Question ID: Q-UNARY-001
Question: What is your experience with distributed systems?
✅ Sending answer: ANS-Q-UNARY-001
============================================================
```

### Client Terminal (when selecting option 1):
```
🧪 TESTING: 1. Unary RPC - AskQuestion
============================================================
📤 Sending question: What is your experience with distributed systems?

✅ RESPONSE RECEIVED:
   Answer ID: ANS-Q-UNARY-001
   Question ID: Q-UNARY-001
   From: Sample Candidate
   Answer: This is a sample answer to: What is your experience with distributed systems?
============================================================
```

---

## 🎓 For Lab Demonstrations

### Demo Sequence:
1. **Open 2 terminals** side-by-side
2. **Start server** (Terminal 1)
3. **Start client** (Terminal 2)
4. **Run option 8** (all tests)
5. **Observe both terminals** - see request/response flow
6. **Explain each pattern** as it executes

### Key Points to Highlight:
- ✅ Unary: Simple request-response
- ✅ Server Streaming: One request, multiple responses
- ✅ Client Streaming: Multiple requests, one response
- ✅ Bidirectional: Real-time two-way communication

---

## 📝 For Viva Preparation

### Questions Examiners Will Ask:

1. **"Explain the architecture"**
   - Show the 2 terminals
   - Explain client-server model
   - Mention HTTP/2 and Protocol Buffers

2. **"What is gRPC?"**
   - Google Remote Procedure Call
   - Uses HTTP/2 and Protocol Buffers
   - High performance, supports streaming

3. **"Show me bidirectional streaming"**
   - Run option 4
   - Show real-time message exchange
   - Explain both sides can send anytime

4. **"What's the advantage over REST?"**
   - Faster (binary protocol)
   - Native streaming support
   - Strong typing with .proto file
   - HTTP/2 multiplexing

5. **"What does the .proto file do?"**
   - Defines service contract
   - Specifies message structures
   - Used to generate code

---

## 🎯 One-Minute Demo Script

**For quick demonstrations:**

1. Start server: `python interview_server.py` ✅
2. Start client: `python interview_client.py` ✅
3. Press `4` (Bidirectional Streaming) ✅
4. Watch real-time conversation ✅

**Say this:**
> "This demonstrates bidirectional streaming where the interviewer and interviewee exchange messages in real-time, just like a live interview. Notice how both sides can send and receive simultaneously - this is only possible with gRPC's HTTP/2-based architecture."

---

## 💡 Pro Tips

1. **Keep both terminals visible** during demo
2. **Explain while it runs** - don't wait for completion
3. **Point out the patterns** - "See how multiple responses stream?"
4. **Mention Protocol Buffers** - "Data is in binary format, very efficient"
5. **Compare to REST** - "This would need WebSockets in REST, gRPC has it built-in"

---

## ✅ Checklist Before Demo

- [ ] Python 3.7+ installed
- [ ] grpcio packages installed
- [ ] All 5 files in same directory
- [ ] Server starts without errors
- [ ] Client connects successfully
- [ ] At least one test runs successfully
- [ ] Understand all 7 RPC methods
- [ ] Can explain each communication pattern
- [ ] Know troubleshooting steps

---

## 🚀 Ready to Go!

**You're all set!** Just follow these steps:
1. Install packages
2. Open 2 terminals
3. Run server → Run client
4. Test with option 8

**For questions, refer to:**
- README.md (detailed documentation)
- THEORY.md (concepts and theory)
- VIVA_QUESTIONS.md (common questions)

**Good luck with your lab! 🎓**
