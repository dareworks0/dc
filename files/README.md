# 🤖 Interview Bot - gRPC Distributed Computing Project

A comprehensive **Interview Bot** system demonstrating all gRPC communication patterns (Unary, Server Streaming, Client Streaming, and Bidirectional Streaming) plus additional advanced services.

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [RPC Methods Explained](#rpc-methods-explained)
- [Project Structure](#project-structure)
- [For Exams and Viva](#for-exams-and-viva)

---

## 🎯 Overview

This project implements an **Interview Bot** using Google's gRPC framework with Python. It simulates a complete technical interview system where:
- **Interviewer** (Server) can ask questions and provide feedback
- **Interviewee** (Client) can answer questions and request information
- Both parties can engage in real-time bidirectional communication

---

## ✨ Features

### 🔹 All 4 Core gRPC Patterns Implemented:
1. **Unary RPC** - Simple request-response (Ask Question → Get Answer)
2. **Server Streaming** - One request, multiple responses (Detailed multi-part answers)
3. **Client Streaming** - Multiple requests, one response (Submit multiple answers → Get feedback)
4. **Bidirectional Streaming** - Real-time two-way communication (Live interview)

### 🔹 3 Additional Advanced Services:
5. **GetQuestionsByDifficulty** - Retrieve questions filtered by difficulty level
6. **EvaluateInterview** - Submit complete interview session for comprehensive evaluation
7. **GetInterviewTips** - Get preparation tips for interviews

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     CLIENT (Interviewee)                     │
│  - Answers questions                                         │
│  - Requests questions by difficulty                          │
│  - Submits interview for evaluation                          │
│  - Gets interview tips                                       │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       │ gRPC (HTTP/2 + Protocol Buffers)
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                     SERVER (Interviewer)                     │
│  - Provides questions from question bank                     │
│  - Evaluates answers                                         │
│  - Gives feedback and scoring                                │
│  - Streams tips and questions                                │
└─────────────────────────────────────────────────────────────┘
```

### Communication Flow:

```
1. UNARY (1→1):
   Client ──[Question]──> Server
   Client <──[Answer]──── Server

2. SERVER STREAMING (1→N):
   Client ──[Question]──> Server
   Client <──[Answer Part 1]── Server
   Client <──[Answer Part 2]── Server
   Client <──[Answer Part 3]── Server

3. CLIENT STREAMING (N→1):
   Client ──[Answer 1]──> Server
   Client ──[Answer 2]──> Server
   Client ──[Answer 3]──> Server
   Client <──[Feedback]──── Server

4. BIDIRECTIONAL (N↔N):
   Client ──[Message 1]──> Server
   Client <──[Response 1]── Server
   Client ──[Message 2]──> Server
   Client <──[Response 2]── Server
   (continues in real-time)
```

---

## 📦 Prerequisites

### Required Software:
- **Python 3.7+** (Check: `python --version` or `python3 --version`)
- **pip** (Python package installer)

### Required Python Packages:
```bash
pip install grpcio grpcio-tools protobuf
```

For systems that require it (like Ubuntu):
```bash
pip install grpcio grpcio-tools protobuf --break-system-packages
```

---

## 🚀 Installation

### Step 1: Clone/Download the Project
```bash
# If you have Git
git clone <repository-url>
cd interview-bot

# Or download and extract the ZIP file
```

### Step 2: Install Dependencies
```bash
# Windows
pip install grpcio grpcio-tools protobuf

# Linux/Mac
pip3 install grpcio grpcio-tools protobuf
```

### Step 3: Generate gRPC Files (Optional)
The project includes pre-generated files, but you can regenerate them:

```bash
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. interview.proto
```

This generates:
- `interview_pb2.py` - Protocol Buffer message definitions
- `interview_pb2_grpc.py` - gRPC service stubs and servicers

---

## ▶️ Running the Application

### Terminal/Command Prompt 1: Start the Server
```bash
python interview_server.py
```

**Expected Output:**
```
============================================================
🚀 STARTING INTERVIEW BOT SERVER
============================================================
📡 Server listening on: localhost:50051
🎯 Available RPC methods:
   1. AskQuestion (Unary)
   2. GetDetailedAnswer (Server Streaming)
   3. SubmitMultipleAnswers (Client Streaming)
   4. ConductInterview (Bidirectional Streaming)
   5. GetQuestionsByDifficulty (Server Streaming)
   6. EvaluateInterview (Client Streaming)
   7. GetInterviewTips (Server Streaming)
============================================================
✅ Server ready! Waiting for client connections...
```

### Terminal/Command Prompt 2: Start the Client
```bash
python interview_client.py
```

**Expected Output:**
```
============================================================
🤖 INTERVIEW BOT CLIENT - Interactive Menu
============================================================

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
============================================================

👉 Enter your choice (0-8):
```

---

## 🔍 RPC Methods Explained

### 1️⃣ **AskQuestion (Unary RPC)**
**Pattern:** Single Request → Single Response

**Use Case:** Interviewer asks one question, interviewee gives one answer.

**Example:**
```
Interviewer: "What is your experience with distributed systems?"
Interviewee: "I have 3 years of experience working with..."
```

**Technical Details:**
- Client sends one `Question` message
- Server responds with one `Answer` message
- Simple synchronous communication

---

### 2️⃣ **GetDetailedAnswer (Server Streaming)**
**Pattern:** Single Request → Multiple Responses

**Use Case:** For complex questions that require multi-part explanations.

**Example:**
```
Question: "Explain microservices architecture in detail"

Answer Part 1: Introduction and definition
Answer Part 2: Key components and services
Answer Part 3: Communication patterns
Answer Part 4: Deployment strategies
Answer Part 5: Best practices and challenges
```

**Technical Details:**
- Client sends one `Question`
- Server streams multiple `Answer` messages
- Client receives answers as they arrive

---

### 3️⃣ **SubmitMultipleAnswers (Client Streaming)**
**Pattern:** Multiple Requests → Single Response

**Use Case:** Interviewee submits answers to multiple questions, then receives overall feedback.

**Example:**
```
[Client streams multiple answers]
Answer 1: "OOP is a programming paradigm..."
Answer 2: "REST API uses HTTP methods..."
Answer 3: "Multithreading enables concurrent..."

[Server provides comprehensive feedback]
Feedback: "Score: 85/100
Strengths: Clear communication, good examples
Improvements: Add more technical depth"
```

**Technical Details:**
- Client streams multiple `Answer` messages
- Server waits for all answers
- Server sends one `Feedback` message

---

### 4️⃣ **ConductInterview (Bidirectional Streaming)**
**Pattern:** Multiple Requests ↔ Multiple Responses

**Use Case:** Real-time interview conversation with immediate back-and-forth.

**Example:**
```
Interviewee: "Hello, I'm ready to start!"
Interviewer: "Great! Let's begin with technical questions..."

Interviewee: "I have experience with Python and Go..."
Interviewer: "Excellent! Can you describe a project?"

Interviewee: "I built a microservices system..."
Interviewer: "How did you handle service discovery?"

[Continues in real-time]
```

**Technical Details:**
- Both client and server stream `Message` objects
- Communication happens concurrently
- Either side can send at any time

---

### 5️⃣ **GetQuestionsByDifficulty (Server Streaming)**
**Pattern:** Single Request → Multiple Responses

**Use Case:** Retrieve multiple interview questions filtered by difficulty level.

**Example:**
```
Request: "Get 5 Medium difficulty Technical questions"

Server streams:
Question 1: "Explain polymorphism with an example"
Question 2: "What is the difference between SQL and NoSQL?"
Question 3: "Describe the MVC architecture pattern"
Question 4: "What is REST API and how does it work?"
Question 5: "Explain multithreading and its advantages"
```

---

### 6️⃣ **EvaluateInterview (Client Streaming)**
**Pattern:** Multiple Requests → Single Response

**Use Case:** Submit complete interview session (all Q&A pairs) for comprehensive evaluation.

**Example:**
```
[Client streams session data]
Session 1: Q: "What is polymorphism?" A: "..." Time: 45s
Session 2: Q: "Explain normalization" A: "..." Time: 60s
Session 3: Q: "What is CAP theorem?" A: "..." Time: 90s

[Server evaluates and responds]
Evaluation Report:
- Total Score: 72/100 (72%)
- Question 1: 18/20 - "Excellent explanation"
- Question 2: 20/20 - "Perfect answer with examples"
- Question 3: 34/60 - "Good start, needs more depth"
- Recommendation: "Hire"
- Overall: "Strong technical foundation with growth potential"
```

---

### 7️⃣ **GetInterviewTips (Server Streaming)**
**Pattern:** Single Request → Multiple Responses

**Use Case:** Get interview preparation tips by category.

**Example:**
```
Request: "Get 5 technical interview tips"

Server streams:
Tip 1: ⭐⭐⭐⭐⭐ "Think aloud - verbalize your thought process"
Tip 2: ⭐⭐⭐⭐⭐ "Ask clarifying questions before solving"
Tip 3: ⭐⭐⭐⭐ "Write clean, readable code"
Tip 4: ⭐⭐⭐⭐ "Test your solution with edge cases"
Tip 5: ⭐⭐⭐ "Admit unknowns but show willingness to learn"
```

---

## 📁 Project Structure

```
interview-bot/
│
├── interview.proto              # Protocol Buffer definition (service + messages)
├── interview_pb2.py             # Generated: Message classes
├── interview_pb2_grpc.py        # Generated: Service stubs and servicers
│
├── interview_server.py          # Server implementation
├── interview_client.py          # Client implementation
│
├── README.md                    # This file
├── THEORY.md                    # Theoretical concepts for exams
└── VIVA_QUESTIONS.md            # Common viva questions with answers
```

---

## 📚 For Exams and Viva

### Key Concepts to Remember:

1. **gRPC** = Google Remote Procedure Call
   - Uses HTTP/2 for transport
   - Uses Protocol Buffers for serialization
   - Faster and more efficient than REST

2. **Protocol Buffers**
   - Language-neutral, platform-neutral data serialization
   - Smaller size than JSON/XML
   - Strongly typed

3. **4 Communication Patterns:**
   - **Unary:** Like a phone call - one question, one answer
   - **Server Streaming:** Like a lecture - speaker talks, audience listens
   - **Client Streaming:** Like a survey - multiple responses, one summary
   - **Bidirectional:** Like a conversation - both sides talk and listen

### Quick Viva Answers:

**Q: Why gRPC over REST?**
A: gRPC is faster (uses HTTP/2 and binary Protocol Buffers), supports streaming natively, has automatic code generation, and provides strong API contracts.

**Q: What is Protocol Buffer?**
A: It's a method to serialize structured data. Like JSON/XML but smaller, faster, and strongly typed.

**Q: What is the difference between Unary and Server Streaming?**
A: Unary is one request → one response. Server Streaming is one request → multiple responses (like pagination or real-time updates).

**Q: Where would you use Bidirectional Streaming?**
A: Real-time chat applications, live collaboration tools, stock market tickers, multiplayer games, or any scenario requiring two-way real-time communication.

**Q: What port does the server use?**
A: 50051 (default gRPC port, but configurable)

---

## 🎓 Interview Bot Use Cases

### Technical Interviews:
- Automated coding assessments
- Real-time problem-solving evaluations
- Progressive difficulty testing

### HR Interviews:
- Behavioral question practice
- Communication skills assessment
- Cultural fit evaluation

### Interview Preparation:
- Practice platform for candidates
- Question bank by difficulty
- Tips and guidance system

### Interview Analytics:
- Performance scoring
- Detailed feedback generation
- Hiring recommendations

---

## 🔧 Troubleshooting

### Problem: "Module not found: grpc"
**Solution:**
```bash
pip install grpcio grpcio-tools protobuf
```

### Problem: "Connection refused"
**Solution:** Make sure the server is running first before starting the client.

### Problem: "Port already in use"
**Solution:** Either:
1. Kill the process using port 50051
2. Or change the port in both server and client files

### Problem: "Import error for interview_pb2"
**Solution:** Make sure you're running commands from the project directory where the `.py` files are located.

---

## 📝 Lab Record Format

### Title:
Implementation of Interview Bot using gRPC with all 4 Streaming Patterns

### Aim:
To implement a distributed interview system using gRPC that demonstrates:
1. Unary RPC
2. Server Streaming RPC
3. Client Streaming RPC
4. Bidirectional Streaming RPC

### Theory:
[See THEORY.md file]

### Procedure:
[See "Running the Application" section above]

### Code:
[Include interview.proto, interview_server.py, interview_client.py]

### Output:
[Include screenshots of server and client terminal outputs]

### Result:
Successfully implemented an Interview Bot system demonstrating all four gRPC communication patterns with additional advanced services.

---

## 🤝 Contributing

For improvements or bug fixes:
1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

---

## 📄 License

This project is created for educational purposes as part of Distributed Computing coursework.

---

## 👥 Authors

**Your Name** - Distributed Computing Lab Project

---

## 🙏 Acknowledgments

- Google gRPC documentation
- Protocol Buffers documentation
- Anthropic's Claude for assistance in development

---

## 📞 Support

For questions or issues:
- Check the VIVA_QUESTIONS.md file
- Review the THEORY.md file
- Consult your instructor

---

**Happy Learning! 🚀**
