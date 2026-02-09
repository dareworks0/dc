from concurrent import futures
import time
import random
import grpc
import interview_pb2
import interview_pb2_grpc

class InterviewBotServicer(interview_pb2_grpc.InterviewBotServicer):
    
    def __init__(self):
        # Question bank organized by difficulty and category
        self.question_bank = {
            "Easy": {
                "Technical": [
                    "What is Object-Oriented Programming?",
                    "Explain the difference between a list and a tuple in Python.",
                    "What is the purpose of a constructor?",
                    "What is the difference between == and === in JavaScript?",
                    "What is a variable?"
                ],
                "Behavioral": [
                    "Tell me about yourself.",
                    "What are your strengths?",
                    "Why do you want to work here?",
                    "What motivates you?",
                    "Describe your ideal work environment."
                ],
                "HR": [
                    "What is your expected salary?",
                    "When can you start?",
                    "Do you have any questions for us?",
                    "Where do you see yourself in 5 years?",
                    "Why did you leave your last job?"
                ]
            },
            "Medium": {
                "Technical": [
                    "Explain the concept of polymorphism with an example.",
                    "What is the difference between SQL and NoSQL databases?",
                    "Describe the MVC architecture pattern.",
                    "What is REST API and how does it work?",
                    "Explain multithreading and its advantages."
                ],
                "Behavioral": [
                    "Describe a challenging project you worked on.",
                    "How do you handle conflicts in a team?",
                    "Tell me about a time you failed and what you learned.",
                    "How do you prioritize tasks when under pressure?",
                    "Describe your leadership style."
                ]
            },
            "Hard": {
                "Technical": [
                    "Design a distributed caching system.",
                    "Explain CAP theorem and its implications.",
                    "How would you design a URL shortening service like bit.ly?",
                    "Implement a thread-safe singleton pattern in your language of choice.",
                    "Explain the differences between gRPC and REST, and when to use each."
                ],
                "Behavioral": [
                    "Describe a situation where you had to make a difficult decision with limited information.",
                    "Tell me about a time you had to convince stakeholders to change direction.",
                    "How would you handle a situation where your team is consistently missing deadlines?",
                    "Describe a complex problem you solved that had significant business impact."
                ]
            }
        }
        
        self.tips_bank = {
            "preparation": [
                ("Research the company", "Thoroughly research the company's products, culture, and recent news before the interview.", 5),
                ("Practice common questions", "Prepare and practice answers to common interview questions.", 4),
                ("Prepare questions", "Have 3-5 thoughtful questions ready to ask the interviewer.", 4),
                ("Review your resume", "Be ready to discuss everything on your resume in detail.", 5),
                ("Mock interviews", "Practice with friends or use online platforms for mock interviews.", 3)
            ],
            "communication": [
                ("STAR method", "Use the STAR (Situation, Task, Action, Result) method for behavioral questions.", 5),
                ("Be concise", "Keep your answers focused and avoid rambling.", 4),
                ("Active listening", "Listen carefully to questions before answering.", 5),
                ("Body language", "Maintain good eye contact and positive body language.", 3),
                ("Speak clearly", "Speak at a moderate pace and articulate your words clearly.", 4)
            ],
            "technical": [
                ("Think aloud", "Verbalize your thought process when solving technical problems.", 5),
                ("Ask clarifying questions", "Don't hesitate to ask for clarification on technical questions.", 5),
                ("Code readability", "Write clean, readable code even under pressure.", 4),
                ("Test your solution", "Always walk through test cases for your solutions.", 4),
                ("Admit unknowns", "It's okay to say you don't know something, but show willingness to learn.", 3)
            ],
            "behavioral": [
                ("Be authentic", "Share genuine experiences rather than fabricated stories.", 5),
                ("Show growth", "Emphasize what you learned from challenges and failures.", 5),
                ("Quantify achievements", "Use numbers and metrics to demonstrate your impact.", 4),
                ("Team player", "Highlight your ability to work collaboratively.", 4),
                ("Positive framing", "Frame negative experiences in a constructive way.", 3)
            ]
        }
    
    # 1. UNARY RPC - Single question, single answer
    def AskQuestion(self, request, context):
        """
        Interviewer asks a single question, interviewee provides a single answer.
        This simulates the basic Q&A pattern.
        """
        print("=" * 70)
        print("📝 UNARY RPC: AskQuestion Request Received")
        print("=" * 70)
        print(f"\n👨‍💼 INTERVIEWER:")
        print(f"   Question ID: {request.question_id}")
        print(f"   ❓ {request.text}")
        print(f"   Category: {request.category}")
        print(f"   Difficulty: {request.difficulty}")
        print(f"   Points: {request.points}")
        print()
        
        # Simulate processing time
        time.sleep(1)
        
        # Create answer (in real scenario, this would come from the interviewee)
        answer = interview_pb2.Answer()
        answer.answer_id = f"ANS-{request.question_id}"
        answer.question_id = request.question_id
        answer.text = f"This is a sample answer to: {request.text}"
        answer.interviewee_name = "Sample Candidate"
        answer.timestamp = int(time.time())
        
        print(f"👤 INTERVIEWEE ({answer.interviewee_name}):")
        print(f"   ✅ {answer.text}")
        print()
        print("=" * 70 + "\n")
        
        return answer
    
    # 2. SERVER STREAMING - Interviewer asks one question, gets multiple clarifying answers
    def GetDetailedAnswer(self, request, context):
        """
        Interviewer asks one question, interviewee provides detailed answer in multiple parts.
        Useful for complex questions that require step-by-step explanation.
        """
        print("=" * 70)
        print("📡 SERVER STREAMING: GetDetailedAnswer Request Received")
        print("=" * 70)
        print(f"\n👨‍💼 INTERVIEWER:")
        print(f"   ❓ {request.text}")
        print(f"\n👤 INTERVIEWEE (Detailed Candidate):")
        print(f"   📤 Sending detailed answer in multiple parts...\n")
        
        # Simulate detailed answer broken into parts
        answer_parts = [
            "Part 1: Introduction and context",
            "Part 2: Main explanation with technical details",
            "Part 3: Practical example demonstrating the concept",
            "Part 4: Edge cases and considerations",
            "Part 5: Conclusion and summary"
        ]
        
        for i, part_text in enumerate(answer_parts, 1):
            answer = interview_pb2.Answer()
            answer.answer_id = f"ANS-{request.question_id}-PART-{i}"
            answer.question_id = request.question_id
            answer.text = f"{part_text}: {request.text}"
            answer.interviewee_name = "Detailed Candidate"
            answer.timestamp = int(time.time())
            
            print(f"   📦 Part {i}/5: {answer.text[:60]}...")
            yield answer
            time.sleep(2)  # Simulate time between parts
        
        print(f"\n✅ All 5 answer parts streamed successfully")
        print("=" * 70 + "\n")
    
    # 3. CLIENT STREAMING - Interviewee sends multiple responses, interviewer gives final feedback
    def SubmitMultipleAnswers(self, request_iterator, context):
        """
        Interviewee submits multiple answers to various questions.
        Interviewer reviews all and provides comprehensive feedback.
        """
        print("=" * 70)
        print("📥 CLIENT STREAMING: SubmitMultipleAnswers Started")
        print("=" * 70)
        
        answers = []
        print(f"\n👤 INTERVIEWEE: Submitting multiple answers...\n")
        for idx, answer in enumerate(request_iterator, 1):
            print(f"   [{idx}] Answer ID: {answer.answer_id}")
            print(f"       Question: {answer.question_id}")
            print(f"       '{answer.text[:60]}...'")
            answers.append(answer)
            time.sleep(0.5)
        
        print(f"\n✅ Total answers received: {len(answers)}")
        print("\n👨‍💼 INTERVIEWER: Analyzing all answers...")
        time.sleep(2)
        
        # Generate comprehensive feedback
        feedback = interview_pb2.Feedback()
        feedback.answers_received = len(answers)
        feedback.total_score = random.randint(60, 95)
        
        feedback.strengths.extend([
            "Clear and structured communication",
            "Good technical knowledge",
            "Provided relevant examples",
            "Demonstrated problem-solving skills"
        ])
        
        feedback.improvements.extend([
            "Could provide more specific metrics",
            "Consider discussing edge cases",
            "Time management could be improved"
        ])
        
        feedback.overall_comment = (
            f"Great job! You submitted {len(answers)} well-thought-out answers. "
            f"Your total score is {feedback.total_score}/100. "
            f"Continue working on the improvement areas mentioned above."
        )
        
        print(f"\n📊 FEEDBACK REPORT:")
        print(f"   Score: {feedback.total_score}/100")
        print(f"   Strengths: {', '.join(feedback.strengths)}")
        print(f"   Areas to improve: {', '.join(feedback.improvements)}")
        print(f"   💬 {feedback.overall_comment}")
        print("=" * 70 + "\n")
        
        return feedback
    
    # 4. BIDIRECTIONAL STREAMING - Real-time interactive interview
    def ConductInterview(self, request_iterator, context):
        print("=" * 70)
        print("💬 BIDIRECTIONAL STREAMING: ConductInterview Started")
        print("=" * 70)
        
        conversation_count = 0
        
        try:
            for incoming_message in request_iterator:
                conversation_count += 1
                sender_name = "INTERVIEWER" if incoming_message.sender == "interviewer" else "INTERVIEWEE"
                print(f"\n👤 {sender_name}: [{incoming_message.message_type}]")
                print(f"   📝 {incoming_message.content}")
                
                response = interview_pb2.Message()
                response.timestamp = int(time.time())
                
                if incoming_message.message_type == "greeting":
                    response.sender = "interviewer"
                    response.message_type = "greeting"
                    response.content = f"Hello! Welcome to the interview. Let's begin!"
                    
                elif incoming_message.message_type == "answer":
                    response.sender = "interviewer"
                    response.message_type = "feedback"
                    responses = [
                        "That's a great point! Can you elaborate more?",
                        "Interesting approach! How would you handle edge cases?",
                        "Good answer! Let me ask you a follow-up question...",
                        "Excellent! Your understanding of the concept is clear."
                    ]
                    response.content = random.choice(responses)
                    
                elif incoming_message.message_type == "question":
                    response.sender = "interviewer"
                    response.message_type = "answer"
                    response.content = "In our company, we value collaboration and innovation."
                    
                else:
                    response.sender = "interviewer"
                    response.message_type = "feedback"
                    response.content = "Thank you for sharing that."
                
                print(f"📤 Sending response: {response.content[:50]}...")
                yield response
                time.sleep(1)
            
            closing = interview_pb2.Message()
            closing.sender = "interviewer"
            closing.message_type = "closing"
            closing.content = f"Thank you! We had {conversation_count} exchanges. We'll contact you soon."
            closing.timestamp = int(time.time())
            
            print(f"\n🏁 Interview concluded after {conversation_count} exchanges")
            print("=" * 60 + "\n")
            yield closing
            
        except Exception as e:
            print(f"Error in ConductInterview: {e}")
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))
    
    # 5. ADDITIONAL: Get interview questions by difficulty
    def GetQuestionsByDifficulty(self, request, context):
        """
        Stream multiple questions filtered by difficulty and optionally by category.
        Useful for interview preparation.
        """
        print("=" * 60)
        print("🎯 GetQuestionsByDifficulty Request Received")
        print("=" * 60)
        print(f"Difficulty: {request.difficulty}")
        print(f"Category: {request.category if request.category else 'All'}")
        print(f"Count requested: {request.count}")
        print("=" * 60)
        
        questions_to_send = []
        
        if request.difficulty in self.question_bank:
            if request.category and request.category in self.question_bank[request.difficulty]:
                # Specific category
                questions_to_send = self.question_bank[request.difficulty][request.category]
            else:
                # All categories for this difficulty
                for category, questions in self.question_bank[request.difficulty].items():
                    questions_to_send.extend([(q, category) for q in questions])
        
        # Limit to requested count
        questions_to_send = questions_to_send[:request.count]
        
        for idx, item in enumerate(questions_to_send, 1):
            if isinstance(item, tuple):
                question_text, category = item
            else:
                question_text = item
                category = request.category if request.category else "General"
            
            question = interview_pb2.Question()
            question.question_id = f"Q-{request.difficulty[:3].upper()}-{idx}"
            question.text = question_text
            question.category = category
            question.difficulty = request.difficulty
            question.points = {"Easy": 10, "Medium": 20, "Hard": 30}[request.difficulty]
            
            print(f"📤 Streaming question {idx}: {question.question_id}")
            yield question
            time.sleep(1)
        
        print(f"✅ Streamed {len(questions_to_send)} questions")
        print("=" * 60 + "\n")
    
    # 6. ADDITIONAL: Submit complete interview for evaluation
    def EvaluateInterview(self, request_iterator, context):
        """
        Receive multiple interview session records (question-answer pairs) and
        provide comprehensive evaluation with scores and recommendations.
        """
        print("=" * 60)
        print("📊 EVALUATE INTERVIEW: Processing session data")
        print("=" * 60)
        
        sessions = []
        session_id = None
        interviewee_name = None
        total_points = 0
        earned_points = 0
        
        for session in request_iterator:
            sessions.append(session)
            session_id = session.session_id
            interviewee_name = session.interviewee_name
            total_points += session.question.points
            
            print(f"📨 Session for Q: {session.question.question_id}")
            print(f"   Answer: {session.answer.text[:40]}...")
            print(f"   Time taken: {session.time_taken}s")
        
        print(f"\n✅ Received {len(sessions)} question-answer pairs")
        print("🔍 Evaluating performance...")
        time.sleep(2)
        
        # Generate evaluation report
        report = interview_pb2.EvaluationReport()
        report.session_id = session_id
        report.interviewee_name = interviewee_name
        report.max_score = total_points
        
        # Score each question
        for session in sessions:
            q_score = interview_pb2.QuestionScore()
            q_score.question_id = session.question.question_id
            q_score.question_text = session.question.text
            q_score.max_score = session.question.points
            
            # Random scoring for demo (70-100% of max)
            score_percentage = random.uniform(0.7, 1.0)
            q_score.score = int(session.question.points * score_percentage)
            earned_points += q_score.score
            
            feedbacks = [
                "Excellent understanding demonstrated!",
                "Good answer, but could be more detailed.",
                "Correct approach, minor improvements needed.",
                "Great problem-solving skills shown!",
                "Solid answer with good examples."
            ]
            q_score.feedback = random.choice(feedbacks)
            
            report.question_scores.append(q_score)
        
        report.total_score = earned_points
        report.percentage = (earned_points / total_points * 100) if total_points > 0 else 0
        
        # Recommendation based on percentage
        if report.percentage >= 85:
            report.recommendation = "Strong Hire"
            report.overall_feedback = "Outstanding performance! Candidate demonstrated excellent knowledge and communication."
        elif report.percentage >= 70:
            report.recommendation = "Hire"
            report.overall_feedback = "Good performance overall. Candidate shows solid understanding with room for growth."
        elif report.percentage >= 55:
            report.recommendation = "Maybe"
            report.overall_feedback = "Mixed performance. Some areas of strength, but significant gaps in others."
        else:
            report.recommendation = "No Hire"
            report.overall_feedback = "Performance below expectations. Candidate needs more preparation."
        
        print(f"\n📊 EVALUATION RESULTS:")
        print(f"   Score: {report.total_score}/{report.max_score} ({report.percentage:.1f}%)")
        print(f"   Recommendation: {report.recommendation}")
        print(f"   Feedback: {report.overall_feedback}")
        print("=" * 60 + "\n")
        
        return report
    
    # 7. ADDITIONAL: Get interview tips
    def GetInterviewTips(self, request, context):
        """
        Stream interview preparation tips based on requested category.
        """
        print("=" * 60)
        print("💡 GetInterviewTips Request Received")
        print("=" * 60)
        print(f"Category: {request.category}")
        print(f"Count requested: {request.count}")
        print("=" * 60)
        
        tips_to_send = []
        
        if request.category in self.tips_bank:
            tips_to_send = self.tips_bank[request.category][:request.count]
        else:
            # Send tips from all categories
            for tips in self.tips_bank.values():
                tips_to_send.extend(tips)
            tips_to_send = tips_to_send[:request.count]
        
        for idx, (title, description, priority) in enumerate(tips_to_send, 1):
            tip = interview_pb2.Tip()
            tip.tip_id = f"TIP-{idx}"
            tip.category = request.category
            tip.title = title
            tip.description = description
            tip.priority = priority
            
            print(f"📤 Streaming tip {idx}: {tip.title}")
            yield tip
            time.sleep(1)
        
        print(f"✅ Streamed {len(tips_to_send)} tips")
        print("=" * 70 + "\n")
    
    # 8. ADDITIONAL: Manual Interview with user-entered questions and answers
    def ManualInterview(self, request_iterator, context):
        """
        Allows interviewer and interviewee to have a manual Q&A session with user-entered questions.
        Real-time bidirectional communication with clear speaker identification.
        """
        print("=" * 70)
        print("📋 MANUAL INTERVIEW: User-Entered Q&A Session Started")
        print("=" * 70)
        
        exchange_count = 0
        
        try:
            for incoming_message in request_iterator:
                exchange_count += 1
                sender_role = incoming_message.role if incoming_message.role else incoming_message.sender
                
                print(f"\n💬 Message #{exchange_count}")
                print(f"👤 {sender_role}: [{incoming_message.message_type}]")
                print(f"   📝 {incoming_message.content}")
                
                # Create response message
                response = interview_pb2.ManualMessage()
                response.timestamp = int(time.time())
                
                if incoming_message.message_type == "question":
                    response.sender = "interviewer"
                    response.role = "Interviewer"
                    response.message_type = "acknowledgment"
                    response.content = f"✅ Question received. Waiting for your answer: '{incoming_message.content}'"
                    
                elif incoming_message.message_type == "answer":
                    response.sender = "interviewer"
                    response.role = "Interviewer"
                    response.message_type = "feedback"
                    feedback_options = [
                        "Great answer! Very insightful.",
                        "Good point! Can you elaborate further?",
                        "Excellent! Your understanding is clear.",
                        "Well explained! Any additional thoughts?",
                        "Good explanation with practical examples!"
                    ]
                    response.content = random.choice(feedback_options)
                    
                else:
                    response.sender = "interviewer"
                    response.role = "Interviewer"
                    response.message_type = "acknowledgment"
                    response.content = "Thank you for your input."
                
                print(f"👨‍💼 {response.role}: [{response.message_type}]")
                print(f"   ✅ {response.content}")
                
                yield response
                time.sleep(1)
            
            # Send closing message
            closing = interview_pb2.ManualMessage()
            closing.sender = "interviewer"
            closing.role = "Interviewer"
            closing.message_type = "closing"
            closing.content = f"Thank you for the interview! We completed {exchange_count} exchanges. We'll be in touch soon."
            closing.timestamp = int(time.time())
            
            print(f"\n🏁 INTERVIEW COMPLETED:")
            print(f"   Total exchanges: {exchange_count}")
            print(f"👨‍💼 Interviewer: [closing]")
            print(f"      {closing.content}")
            print("=" * 70 + "\n")
            
            yield closing
            
        except Exception as e:
            print(f"❌ Error in ManualInterview: {e}")
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(str(e))


def serve():
    """
    Start the gRPC server on port 50051
    """
    print("\n" + "=" * 70)
    print("🚀 STARTING INTERVIEW BOT SERVER")
    print("=" * 70)
    print("📡 Server listening on: localhost:50051")
    print("🎯 Available RPC methods:")
    print("   1. AskQuestion (Unary)")
    print("   2. GetDetailedAnswer (Server Streaming)")
    print("   3. SubmitMultipleAnswers (Client Streaming)")
    print("   4. ConductInterview (Bidirectional Streaming)")
    print("   5. GetQuestionsByDifficulty (Server Streaming)")
    print("   6. EvaluateInterview (Client Streaming)")
    print("   7. GetInterviewTips (Server Streaming)")
    print("   8. ManualInterview (Bidirectional Streaming - User Input)")
    print("=" * 70)
    print("✅ Server ready! Waiting for client connections...\n")
    
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    interview_pb2_grpc.add_InterviewBotServicer_to_server(InterviewBotServicer(), server)
    server.add_insecure_port("localhost:50051")
    server.start()
    
    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        print("\n\n🛑 Server shutting down...")
        server.stop(0)


if __name__ == "__main__":
    serve()
