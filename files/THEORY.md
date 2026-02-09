# 📚 Theory - Interview Bot gRPC Project

## Table of Contents
1. [Introduction to Distributed Computing](#1-introduction-to-distributed-computing)
2. [Remote Procedure Call (RPC)](#2-remote-procedure-call-rpc)
3. [gRPC Framework](#3-grpc-framework)
4. [Protocol Buffers](#4-protocol-buffers)
5. [Communication Patterns](#5-communication-patterns)
6. [HTTP/2 Protocol](#6-http2-protocol)
7. [Project Architecture](#7-project-architecture)

---

## 1. Introduction to Distributed Computing

### What is Distributed Computing?
Distributed computing is a field of computer science that studies distributed systems. A **distributed system** is a system whose components are located on different networked computers, which communicate and coordinate their actions by passing messages to one another.

### Characteristics:
- **Concurrency**: Components run simultaneously
- **Lack of global clock**: No single time source
- **Independent failures**: Components can fail independently
- **Scalability**: Can grow by adding more machines
- **Transparency**: Hide complexity from users

### Why Distributed Systems?
1. **Resource Sharing**: Share hardware, software, data
2. **Performance**: Parallel processing for better speed
3. **Reliability**: No single point of failure
4. **Scalability**: Handle growing workloads
5. **Geographic Distribution**: Serve users globally

### Examples:
- Google Search (distributed servers worldwide)
- Netflix (content delivery network)
- WhatsApp (messaging across continents)
- Banking systems (ATMs, mobile apps, branches)

---

## 2. Remote Procedure Call (RPC)

### What is RPC?
Remote Procedure Call (RPC) is a protocol that allows a program to execute a procedure (subroutine) in another address space (commonly on another computer on a shared network) without the programmer explicitly coding the details for the remote interaction.

### How RPC Works:

```
┌─────────────┐                          ┌─────────────┐
│   CLIENT    │                          │   SERVER    │
│             │                          │             │
│  1. Call    │                          │             │
│  Function   │                          │             │
│      ↓      │                          │             │
│  2. Marshal │──── 3. Network ────────>│ 4. Unmarshal│
│  Parameters │      Request             │  Parameters │
│             │                          │      ↓      │
│             │                          │  5. Execute │
│             │                          │  Function   │
│             │                          │      ↓      │
│  8. Return  │<──── 7. Network ─────────│  6. Marshal │
│  Results    │      Response            │  Results    │
└─────────────┘                          └─────────────┘
```

### RPC Steps:
1. **Client calls** remote procedure as if it's local
2. **Client stub** marshals (packages) parameters
3. **Network layer** transmits the request
4. **Server stub** unmarshals (unpacks) parameters
5. **Server executes** the actual procedure
6. **Server stub marshals** the results
7. **Network layer** transmits the response
8. **Client stub unmarshals** and returns results

### Benefits of RPC:
- **Abstraction**: Hide network complexity
- **Ease of use**: Like calling local functions
- **Language independence**: Different languages can communicate
- **Efficiency**: Optimized network communication

---

## 3. gRPC Framework

### What is gRPC?
**gRPC** (Google Remote Procedure Call) is a modern, open-source, high-performance RPC framework developed by Google. It can efficiently connect services in and across data centers.

### Key Features:

1. **Protocol Buffers**: Uses protobuf for serialization
2. **HTTP/2**: Built on HTTP/2 for transport
3. **Bidirectional Streaming**: Supports full-duplex communication
4. **Language Support**: Works with 10+ programming languages
5. **Pluggable**: Authentication, load balancing, etc.
6. **Deadlines/Timeouts**: Client can specify time limits
7. **Cancellation**: Either side can cancel

### gRPC vs REST:

| Feature | gRPC | REST |
|---------|------|------|
| Protocol | HTTP/2 | HTTP/1.1 |
| Data Format | Protocol Buffers (binary) | JSON (text) |
| Performance | Faster (binary, multiplexing) | Slower (text, multiple connections) |
| Streaming | Native support | Not native |
| Browser Support | Limited (needs proxy) | Full support |
| Code Generation | Automatic | Manual or third-party tools |
| API Contract | Strict (.proto files) | Flexible (OpenAPI optional) |

### When to Use gRPC:
- ✅ Microservices communication
- ✅ Real-time streaming applications
- ✅ Mobile to server communication
- ✅ High-performance requirements
- ✅ Polyglot environments (multiple languages)

### When to Use REST:
- ✅ Public-facing APIs
- ✅ Browser-based applications
- ✅ Simple CRUD operations
- ✅ Human-readable format needed
- ✅ Wide client compatibility required

---

## 4. Protocol Buffers

### What are Protocol Buffers?
Protocol Buffers (protobuf) is a method developed by Google for serializing structured data. It's similar to XML or JSON, but smaller, faster, and simpler.

### Characteristics:
- **Language-neutral**: Define once, use in any language
- **Platform-neutral**: Works on any OS
- **Extensible**: Can add new fields without breaking old code
- **Efficient**: Binary format is compact
- **Fast**: Faster parsing than XML/JSON

### Example `.proto` File:

```protobuf
syntax = "proto3";

package interview;

// Define a message (like a class)
message Question {
  string question_id = 1;
  string text = 2;
  string category = 3;
  string difficulty = 4;
  int32 points = 5;
}

// Define a service (like an interface)
service InterviewBot {
  rpc AskQuestion (Question) returns (Answer);
}
```

### Field Numbers:
- Each field has a unique number
- These numbers identify fields in binary format
- Never change field numbers (breaks compatibility)

### Size Comparison:

**JSON** (85 bytes):
```json
{
  "question_id": "Q1",
  "text": "What is OOP?",
  "category": "Technical",
  "difficulty": "Easy",
  "points": 10
}
```

**Protocol Buffer** (35 bytes - binary):
Much smaller, faster to parse!

---

## 5. Communication Patterns

### 5.1 Unary RPC (Simple Request-Response)

**Pattern:** Client sends ONE request → Server sends ONE response

**Visual:**
```
Client ──[Request]──> Server
Client <──[Response]── Server
```

**Use Cases:**
- Simple queries (fetch user profile)
- CRUD operations (create, read, update, delete)
- Authentication requests

**Example:**
```
Client: "What is the capital of France?"
Server: "Paris"
```

**In Interview Bot:**
- Interviewer asks: "What is your experience?"
- Interviewee answers: "I have 3 years..."

---

### 5.2 Server Streaming RPC

**Pattern:** Client sends ONE request → Server sends MULTIPLE responses

**Visual:**
```
Client ──[Request]──> Server
Client <──[Response 1]── Server
Client <──[Response 2]── Server
Client <──[Response 3]── Server
Client <──[Response N]── Server
```

**Use Cases:**
- Downloading large files in chunks
- Stock price updates
- News feed updates
- Pagination results

**Example:**
```
Client: "Show me all employees in department X"
Server: → Employee 1
Server: → Employee 2
Server: → Employee 3
...
```

**In Interview Bot:**
- Question: "Explain microservices in detail"
- Answer Part 1: "Introduction..."
- Answer Part 2: "Components..."
- Answer Part 3: "Communication..."
- Answer Part 4: "Deployment..."

---

### 5.3 Client Streaming RPC

**Pattern:** Client sends MULTIPLE requests → Server sends ONE response

**Visual:**
```
Client ──[Request 1]──> Server
Client ──[Request 2]──> Server
Client ──[Request 3]──> Server
Client ──[Request N]──> Server
Client <──[Response]──── Server
```

**Use Cases:**
- File uploads in chunks
- IoT sensor data collection
- Batch processing
- Log aggregation

**Example:**
```
Client: → Temperature reading 1
Client: → Temperature reading 2
Client: → Temperature reading 3
...
Server: "Average temperature: 25°C"
```

**In Interview Bot:**
- Submit Answer 1
- Submit Answer 2
- Submit Answer 3
- Submit Answer 4
- Receive: "Overall Score: 85/100, Feedback: ..."

---

### 5.4 Bidirectional Streaming RPC

**Pattern:** Client and Server send MULTIPLE messages to each other SIMULTANEOUSLY

**Visual:**
```
Client ──[Message 1]──> Server
Client <──[Message 1]── Server
Client ──[Message 2]──> Server
Client <──[Message 2]── Server
Client ──[Message 3]──> Server
...
```

**Use Cases:**
- Chat applications
- Video conferencing
- Online gaming
- Collaborative editing
- Real-time monitoring

**Example (Chat):**
```
User A: "Hello!"
User B: "Hi there!"
User A: "How are you?"
User B: "I'm good, thanks!"
```

**In Interview Bot:**
- Interviewee: "Hello, ready to start!"
- Interviewer: "Great! Let's begin..."
- Interviewee: "My experience is..."
- Interviewer: "Can you elaborate?"
- Interviewee: "Sure, I worked on..."
(continues in real-time)

---

## 6. HTTP/2 Protocol

### Why HTTP/2?
gRPC uses HTTP/2 as its transport protocol, which provides significant advantages over HTTP/1.1.

### Key Features of HTTP/2:

#### 1. **Multiplexing**
Multiple requests/responses over a single TCP connection

```
HTTP/1.1 (3 Connections):
Connection 1: [Request 1]──>[Response 1]
Connection 2: [Request 2]──>[Response 2]
Connection 3: [Request 3]──>[Response 3]

HTTP/2 (1 Connection):
Connection: [Req1][Req2][Req3] ↔ [Res1][Res2][Res3]
```

#### 2. **Binary Protocol**
- HTTP/1.1: Text-based
- HTTP/2: Binary (faster parsing)

#### 3. **Header Compression**
- Reduces overhead
- HPACK compression algorithm

#### 4. **Server Push**
- Server can send resources before client asks

#### 5. **Stream Prioritization**
- Important requests get priority

### Benefits for gRPC:
- **Lower Latency**: Multiplexing reduces round trips
- **Better Performance**: Binary protocol is faster
- **Streaming Support**: Native bidirectional streaming
- **Efficiency**: Less overhead

---

## 7. Project Architecture

### System Components:

```
┌─────────────────────────────────────────────────────────────┐
│                        CLIENT SIDE                           │
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │          interview_client.py                        │    │
│  │                                                     │    │
│  │  - User Interface (Menu)                           │    │
│  │  - Message Generation                              │    │
│  │  - Response Handling                               │    │
│  └──────────────────┬──────────────────────────────────┘    │
│                     │                                        │
│  ┌──────────────────▼─────────────────────────────────┐    │
│  │       interview_pb2_grpc.py (Stub)                 │    │
│  │                                                     │    │
│  │  - InterviewBotStub                                │    │
│  │  - Marshalling/Unmarshalling                       │    │
│  └──────────────────┬──────────────────────────────────┘    │
└────────────────────┼──────────────────────────────────────┘
                     │
                     │ gRPC Channel (HTTP/2)
                     │ localhost:50051
                     │
┌────────────────────▼──────────────────────────────────────┐
│                      SERVER SIDE                           │
│                                                            │
│  ┌──────────────────────────────────────────────────┐    │
│  │    interview_pb2_grpc.py (Servicer)              │    │
│  │                                                   │    │
│  │  - add_InterviewBotServicer_to_server()          │    │
│  │  - Unmarshalling/Marshalling                     │    │
│  └──────────────────┬───────────────────────────────┘    │
│                     │                                      │
│  ┌──────────────────▼───────────────────────────────┐    │
│  │       interview_server.py                         │    │
│  │                                                   │    │
│  │  - InterviewBotServicer                          │    │
│  │    • AskQuestion()                               │    │
│  │    • GetDetailedAnswer()                         │    │
│  │    • SubmitMultipleAnswers()                     │    │
│  │    • ConductInterview()                          │    │
│  │    • GetQuestionsByDifficulty()                  │    │
│  │    • EvaluateInterview()                         │    │
│  │    • GetInterviewTips()                          │    │
│  │                                                   │    │
│  │  - Question Bank (Data)                          │    │
│  │  - Tips Bank (Data)                              │    │
│  │  - Evaluation Logic                              │    │
│  └───────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

### Data Flow:

1. **Client Request:**
   ```
   User Input → Client Code → Stub (Marshal) → Network
   ```

2. **Server Processing:**
   ```
   Network → Servicer (Unmarshal) → Business Logic → Response Generation
   ```

3. **Server Response:**
   ```
   Response → Servicer (Marshal) → Network
   ```

4. **Client Reception:**
   ```
   Network → Stub (Unmarshal) → Client Code → User Display
   ```

### File Roles:

| File | Purpose |
|------|---------|
| `interview.proto` | API contract definition |
| `interview_pb2.py` | Generated message classes |
| `interview_pb2_grpc.py` | Generated service stubs & servicers |
| `interview_server.py` | Server implementation & business logic |
| `interview_client.py` | Client implementation & user interface |

---

## Summary: Key Points for Exams

### 1. Distributed Computing
- Multiple computers working together
- Communication through message passing
- Benefits: scalability, reliability, resource sharing

### 2. RPC
- Call remote functions as if they're local
- Hides network complexity
- Client stub + Server stub handle marshalling

### 3. gRPC
- Modern RPC framework by Google
- Uses HTTP/2 and Protocol Buffers
- Supports 4 communication patterns
- Language-independent

### 4. Protocol Buffers
- Binary serialization format
- Smaller and faster than JSON
- Strongly typed
- Language-neutral

### 5. Communication Patterns
- **Unary**: 1→1 (simple request-response)
- **Server Streaming**: 1→N (one request, multiple responses)
- **Client Streaming**: N→1 (multiple requests, one response)
- **Bidirectional**: N↔N (full-duplex communication)

### 6. HTTP/2
- Binary protocol (faster than HTTP/1.1)
- Multiplexing (multiple requests over one connection)
- Header compression
- Native streaming support

### 7. Interview Bot Project
- Demonstrates all 4 gRPC patterns
- Interviewer (Server) ↔ Interviewee (Client)
- Question bank, evaluation, tips
- Real-world distributed system example

---

**Remember:** The key advantage of gRPC is that it makes distributed systems programming as easy as calling local functions, while providing high performance, streaming support, and cross-language compatibility!
