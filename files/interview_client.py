import grpc
import interview_pb2
import interview_pb2_grpc
import time
import random


def generate_answer_stream():
    """
    Generator for client streaming - simulates interviewee submitting multiple answers
    """
    answers = [
        ("What is OOP?", "Object-Oriented Programming is a paradigm based on objects and classes..."),
        ("Explain REST API", "REST API is an architectural style for networked applications..."),
        ("What is multithreading?", "Multithreading allows concurrent execution of multiple threads..."),
        ("Describe MVC pattern", "MVC separates application into Model, View, and Controller..."),
        ("What is a database index?", "An index improves query performance by creating fast lookup structures...")
    ]
    
    print("\n📤 Starting to submit answers...")
    for idx, (question, answer_text) in enumerate(answers, 1):
        answer = interview_pb2.Answer()
        answer.answer_id = f"ANS-CLIENT-{idx}"
        answer.question_id = f"Q-{idx}"
        answer.text = answer_text
        answer.interviewee_name = "John Doe"
        answer.timestamp = int(time.time())
        
        print(f"   Submitting answer {idx}/5: {answer.question_id}")
        yield answer
        time.sleep(1)


def generate_interview_conversation():
    """
    Generator for bidirectional streaming - simulates real-time interview conversation
    """
    conversation = [
        ("greeting", "Hello! I'm excited to interview for the software engineer position."),
        ("answer", "I have 3 years of experience in Python and distributed systems."),
        ("answer", "I would use a load balancer and implement caching to handle high traffic."),
        ("question", "What is the team structure like?"),
        ("answer", "Yes, I've worked with microservices architecture extensively."),
        ("answer", "I believe communication and collaboration are key to successful projects.")
    ]
    
    print("\n💬 Starting interview conversation...")
    for idx, (msg_type, content) in enumerate(conversation, 1):
        message = interview_pb2.Message()
        message.sender = "interviewee"
        message.message_type = msg_type
        message.content = content
        message.timestamp = int(time.time())
        
        print(f"   Sending message {idx}: [{msg_type}] {content[:50]}...")
        yield message
        time.sleep(2)


def generate_interview_sessions():
    """
    Generator for evaluation - simulates complete interview session data
    """
    questions_answers = [
        ("What is polymorphism?", "Polymorphism allows objects of different types to be treated uniformly...", 45),
        ("Explain database normalization", "Normalization is the process of organizing data to reduce redundancy...", 60),
        ("What is the CAP theorem?", "CAP theorem states that a distributed system can only guarantee two of three...", 90),
        ("Describe design patterns you know", "I'm familiar with Singleton, Factory, Observer, and Strategy patterns...", 50),
    ]
    
    print("\n📊 Submitting interview session data for evaluation...")
    session_id = f"SESSION-{int(time.time())}"
    
    for idx, (q_text, a_text, time_taken) in enumerate(questions_answers, 1):
        session = interview_pb2.InterviewSession()
        session.session_id = session_id
        session.interviewee_name = "Jane Smith"
        
        # Question
        session.question.question_id = f"Q-EVAL-{idx}"
        session.question.text = q_text
        session.question.category = "Technical"
        session.question.difficulty = "Medium"
        session.question.points = 20
        
        # Answer
        session.answer.answer_id = f"ANS-EVAL-{idx}"
        session.answer.question_id = session.question.question_id
        session.answer.text = a_text
        session.answer.interviewee_name = "Jane Smith"
        session.answer.timestamp = int(time.time())
        
        session.time_taken = time_taken
        
        print(f"   Submitting session {idx}/4: {session.question.question_id}")
        yield session
        time.sleep(1)


def test_unary_rpc(stub):
    """
    Test Method 1: Unary RPC - Ask a single question, get a single answer
    """
    print("\n" + "=" * 70)
    print("🧪 TESTING: 1. Unary RPC - AskQuestion")
    print("=" * 70)
    
    question = interview_pb2.Question()
    question.question_id = "Q-UNARY-001"
    question.text = "What is your experience with distributed systems?"
    question.category = "Technical"
    question.difficulty = "Medium"
    question.points = 20
    
    print(f"\n👨‍💼 INTERVIEWER:")
    print(f"   ❓ {question.text}")
    
    try:
        answer = stub.AskQuestion(question)
        print(f"\n👤 INTERVIEWEE ({answer.interviewee_name}):")
        print(f"   ✅ {answer.text}")
    except grpc.RpcError as e:
        print(f"❌ RPC failed: {e.code()}: {e.details()}")
    
    print("=" * 70)


def test_server_streaming(stub):
    """
    Test Method 2: Server Streaming - Get detailed answer in multiple parts
    """
    print("\n" + "=" * 70)
    print("🧪 TESTING: 2. Server Streaming - GetDetailedAnswer")
    print("=" * 70)
    
    question = interview_pb2.Question()
    question.question_id = "Q-STREAM-001"
    question.text = "Explain the gRPC architecture and its components in detail"
    question.category = "Technical"
    question.difficulty = "Hard"
    question.points = 30
    
    print(f"\n👨‍💼 INTERVIEWER:")
    print(f"   ❓ {question.text}\n")
    
    try:
        answer_stream = stub.GetDetailedAnswer(question)
        part_count = 0
        
        print(f"👤 INTERVIEWEE: (Streaming detailed answer in parts)\n")
        for answer in answer_stream:
            part_count += 1
            print(f"   📦 Part {part_count}: {answer.text[:65]}...")
        
        print(f"\n✅ Received {part_count} answer parts successfully")
    except grpc.RpcError as e:
        print(f"❌ RPC failed: {e.code()}: {e.details()}")
    
    print("=" * 70)


def test_client_streaming(stub):
    """
    Test Method 3: Client Streaming - Submit multiple answers, get final feedback
    """
    print("\n" + "=" * 70)
    print("🧪 TESTING: 3. Client Streaming - SubmitMultipleAnswers")
    print("=" * 70)
    
    try:
        feedback = stub.SubmitMultipleAnswers(generate_answer_stream())
        
        print(f"\n✅ FEEDBACK FROM INTERVIEWER:")
        print(f"   Total Answers Reviewed: {feedback.answers_received}")
        print(f"   Score: {feedback.total_score}/100")
        print(f"\n   💪 Strengths:")
        for strength in feedback.strengths:
            print(f"      • {strength}")
        print(f"\n   📈 Areas for improvement:")
        for improvement in feedback.improvements:
            print(f"      • {improvement}")
        print(f"\n   💬 Overall Comment:")
        print(f"      '{feedback.overall_comment}'")
    except grpc.RpcError as e:
        print(f"❌ RPC failed: {e.code()}: {e.details()}")
    
    print("=" * 70)


def test_bidirectional_streaming(stub):
    """
    Test Method 4: Bidirectional Streaming - Real-time interview conversation
    """
    print("\n" + "=" * 70)
    print("🧪 TESTING: 4. Bidirectional Streaming - ConductInterview")
    print("=" * 70)
    
    try:
        response_stream = stub.ConductInterview(generate_interview_conversation())
        
        print("\n📥 Interview in progress (Real-time bidirectional exchange):\n")
        message_count = 0
        
        for response in response_stream:
            message_count += 1
            sender_name = "👨‍💼 INTERVIEWER" if response.sender == "interviewer" else "👤 INTERVIEWEE"
            print(f"{sender_name}: [{response.message_type}]")
            print(f"   {response.content}\n")
        
        print(f"✅ Interview completed with {message_count} total exchanges")
    except grpc.RpcError as e:
        print(f"❌ RPC failed: {e.code()}: {e.details()}")
    
    print("=" * 70)


def test_get_questions_by_difficulty(stub):
    """
    Test Method 5: Get questions filtered by difficulty
    """
    print("\n" + "=" * 70)
    print("🧪 TESTING: 5. Get Questions by Difficulty")
    print("=" * 70)
    
    request = interview_pb2.DifficultyRequest()
    request.difficulty = "Medium"
    request.category = "Technical"
    request.count = 5
    
    print(f"📤 Requesting {request.count} {request.difficulty} questions")
    print(f"   Category: {request.category}")
    print("\n📥 Receiving questions...\n")
    
    try:
        question_stream = stub.GetQuestionsByDifficulty(request)
        question_count = 0
        
        for question in question_stream:
            question_count += 1
            print(f"📋 Question {question_count}:")
            print(f"   ID: {question.question_id}")
            print(f"   Text: {question.text}")
            print(f"   Category: {question.category}")
            print(f"   Difficulty: {question.difficulty}")
            print(f"   Points: {question.points}")
            print()
        
        print(f"✅ Received {question_count} questions")
    except grpc.RpcError as e:
        print(f"❌ RPC failed: {e.code()}: {e.details()}")
    
    print("=" * 70)


def test_evaluate_interview(stub):
    """
    Test Method 6: Submit complete interview for evaluation
    """
    print("\n" + "=" * 70)
    print("🧪 TESTING: 6. Evaluate Complete Interview")
    print("=" * 70)
    
    try:
        report = stub.EvaluateInterview(generate_interview_sessions())
        
        print(f"\n✅ EVALUATION REPORT RECEIVED:")
        print(f"   Session ID: {report.session_id}")
        print(f"   Candidate: {report.interviewee_name}")
        print(f"   Score: {report.total_score}/{report.max_score} ({report.percentage:.1f}%)")
        print(f"   Recommendation: {report.recommendation}")
        print(f"\n   📊 Individual Question Scores:")
        
        for idx, q_score in enumerate(report.question_scores, 1):
            print(f"\n   Question {idx}:")
            print(f"      ID: {q_score.question_id}")
            print(f"      Question: {q_score.question_text}")
            print(f"      Score: {q_score.score}/{q_score.max_score}")
            print(f"      Feedback: {q_score.feedback}")
        
        print(f"\n   💬 Overall Feedback:")
        print(f"      {report.overall_feedback}")
    except grpc.RpcError as e:
        print(f"❌ RPC failed: {e.code()}: {e.details()}")
    
    print("=" * 70)


def test_get_interview_tips(stub):
    """
    Test Method 7: Get interview preparation tips
    """
    print("\n" + "=" * 70)
    print("🧪 TESTING: 7. Get Interview Tips")
    print("=" * 70)
    
    request = interview_pb2.TipRequest()
    request.category = "technical"
    request.count = 5
    
    print(f"📤 Requesting {request.count} tips for category: {request.category}")
    print("\n📥 Receiving tips...\n")
    
    try:
        tip_stream = stub.GetInterviewTips(request)
        tip_count = 0
        
        for tip in tip_stream:
            tip_count += 1
            priority_stars = "⭐" * tip.priority
            print(f"💡 Tip {tip_count}:")
            print(f"   Title: {tip.title}")
            print(f"   Priority: {priority_stars} ({tip.priority}/5)")
            print(f"   Description: {tip.description}")
            print()
        
        print(f"✅ Received {tip_count} tips")
    except grpc.RpcError as e:
        print(f"❌ RPC failed: {e.code()}: {e.details()}")
    
    print("=" * 70)


def generate_manual_interview():
    """
    Generator for manual interview - allows user to input questions and answers
    """
    print("\n" + "📋 MANUAL INTERVIEW - Enter your own questions and answers" + "\n")
    
    while True:
        print("\nChoose an action:")
        print("  1. Ask a question (as Interviewer)")
        print("  2. Answer a question (as Candidate)")
        print("  3. End interview")
        choice = input("👉 Your choice (1-3): ").strip()
        
        if choice == "1":
            question_text = input("\n👨‍💼 Enter your question: ").strip()
            if question_text:
                message = interview_pb2.ManualMessage()
                message.sender = "interviewer"
                message.role = "Interviewer"
                message.content = question_text
                message.message_type = "question"
                message.timestamp = int(time.time())
                yield message
        
        elif choice == "2":
            answer_text = input("\n👤 Enter your answer: ").strip()
            if answer_text:
                message = interview_pb2.ManualMessage()
                message.sender = "interviewee"
                message.role = "Candidate"
                message.content = answer_text
                message.message_type = "answer"
                message.timestamp = int(time.time())
                yield message
        
        elif choice == "3":
            print("\n✅ Ending interview...")
            break
        
        else:
            print("❌ Invalid choice! Please select 1-3.")


def test_manual_interview(stub):
    """
    Test Method 8: Manual Interview with user-entered questions and answers
    """
    print("\n" + "=" * 70)
    print("🧪 TESTING: 8. Manual Interview - User-Entered Q&A")
    print("=" * 70)
    
    try:
        response_stream = stub.ManualInterview(generate_manual_interview())
        
        print("\n" + "=" * 70)
        print("📊 INTERVIEW RESPONSES FROM INTERVIEWER:")
        print("=" * 70)
        
        for response in response_stream:
            sender_name = "👨‍💼 INTERVIEWER" if response.sender == "interviewer" else "👤 CANDIDATE"
            print(f"\n{sender_name}: [{response.message_type}]")
            print(f"   {response.content}")
    
    except grpc.RpcError as e:
        print(f"❌ RPC failed: {e.code()}: {e.details()}")
    
    print("\n" + "=" * 70)


def run_interactive_menu(stub):
    """
    Interactive menu for testing different RPC methods
    """
    while True:
        print("\n" + "=" * 70)
        print("🤖 INTERVIEW BOT CLIENT - Interactive Menu")
        print("=" * 70)
        print("\nAvailable RPC Methods:")
        print("  1. AskQuestion (Unary RPC)")
        print("  2. GetDetailedAnswer (Server Streaming)")
        print("  3. SubmitMultipleAnswers (Client Streaming)")
        print("  4. ConductInterview (Bidirectional Streaming)")
        print("  5. GetQuestionsByDifficulty (Server Streaming)")
        print("  6. EvaluateInterview (Client Streaming)")
        print("  7. GetInterviewTips (Server Streaming)")
        print("  8. ManualInterview (User-Entered Q&A)")
        print("  9. Run ALL tests")
        print("  0. Exit")
        print("=" * 70)
        
        choice = input("\n👉 Enter your choice (0-9): ").strip()
        
        if choice == "1":
            test_unary_rpc(stub)
        elif choice == "2":
            test_server_streaming(stub)
        elif choice == "3":
            test_client_streaming(stub)
        elif choice == "4":
            test_bidirectional_streaming(stub)
        elif choice == "5":
            test_get_questions_by_difficulty(stub)
        elif choice == "6":
            test_evaluate_interview(stub)
        elif choice == "7":
            test_get_interview_tips(stub)
        elif choice == "8":
            test_manual_interview(stub)
        elif choice == "9":
            print("\n🚀 Running all tests sequentially...\n")
            test_unary_rpc(stub)
            time.sleep(2)
            test_server_streaming(stub)
            time.sleep(2)
            test_client_streaming(stub)
            time.sleep(2)
            test_bidirectional_streaming(stub)
            time.sleep(2)
            test_get_questions_by_difficulty(stub)
            time.sleep(2)
            test_evaluate_interview(stub)
            time.sleep(2)
            test_get_interview_tips(stub)
            print("\n✅ All tests completed!")
        elif choice == "0":
            print("\n👋 Exiting... Goodbye!")
            break
        else:
            print("\n❌ Invalid choice! Please select 0-9.")
        
        input("\n⏎ Press Enter to continue...")


def run():
    """
    Main function to connect to server and run the client
    """
    print("\n" + "=" * 70)
    print("🚀 INTERVIEW BOT CLIENT STARTING")
    print("=" * 70)
    print("📡 Connecting to server at: localhost:50051")
    
    try:
        with grpc.insecure_channel('localhost:50051') as channel:
            stub = interview_pb2_grpc.InterviewBotStub(channel)
            print("✅ Connected successfully!")
            
            run_interactive_menu(stub)
            
    except grpc.RpcError as e:
        print(f"\n❌ Connection failed: {e.code()}: {e.details()}")
        print("💡 Make sure the server is running on localhost:50051")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")


if __name__ == "__main__":
    run()
