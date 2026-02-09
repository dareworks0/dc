#!/usr/bin/env python3
"""
Quick demo to test the updated features with improved clarity
"""
import grpc
import interview_pb2
import interview_pb2_grpc
import time
import sys

def test_unary_with_clarity(stub):
    """Test the improved unary RPC with clear speaker identification"""
    print("\n" + "="*70)
    print("✨ DEMO: Improved Clarity in Unary RPC")
    print("="*70)
    
    question = interview_pb2.Question()
    question.question_id = "Q-DEMO-001"
    question.text = "Explain the differences between gRPC and REST APIs"
    question.category = "Technical"
    question.difficulty = "Medium"
    question.points = 20
    
    print(f"\n👨‍💼 INTERVIEWER:")
    print(f"   ❓ {question.text}")
    
    try:
        answer = stub.AskQuestion(question)
        print(f"\n👤 INTERVIEWEE ({answer.interviewee_name}):")
        print(f"   ✅ {answer.text}")
        print(f"\n✓ Clear identification of who spoke: INTERVIEWER and INTERVIEWEE")
        return True
    except grpc.RpcError as e:
        print(f"❌ Error: {e.code()}: {e.details()}")
        return False
    finally:
        print("="*70)

def test_manual_interview_demo(stub):
    """Demo of the new manual interview feature"""
    print("\n" + "="*70)
    print("✨ NEW FEATURE: Manual Interview with User Input")
    print("="*70)
    print("\nDemonstrating user-entered Q&A exchange:\n")
    
    def demo_manual_exchange():
        # Interviewer asks a question
        msg1 = interview_pb2.ManualMessage()
        msg1.sender = "interviewer"
        msg1.role = "Interviewer"
        msg1.content = "Tell me about your experience with microservices"
        msg1.message_type = "question"
        msg1.timestamp = int(time.time())
        print(f"👨‍💼 INTERVIEWER: [question]")
        print(f"   {msg1.content}\n")
        yield msg1
        time.sleep(1)
        
        # Candidate answers
        msg2 = interview_pb2.ManualMessage()
        msg2.sender = "interviewee"
        msg2.role = "Candidate"
        msg2.content = "I have 3 years of experience building microservices with Docker and Kubernetes"
        msg2.message_type = "answer"
        msg2.timestamp = int(time.time())
        print(f"👤 CANDIDATE: [answer]")
        print(f"   {msg2.content}\n")
        yield msg2
    
    try:
        response_stream = stub.ManualInterview(demo_manual_exchange())
        
        print("Responses from Interviewer:\n")
        for response in response_stream:
            sender_role = response.role if response.role else response.sender
            print(f"👨‍💼 {sender_role}: [{response.message_type}]")
            print(f"   {response.content}\n")
        
        print("✓ Manual interview allows custom Q&A with clear speaker roles")
        return True
    except grpc.RpcError as e:
        print(f"❌ Error: {e.code()}: {e.details()}")
        return False
    finally:
        print("="*70)

def main():
    print("\n" + "="*70)
    print("🤖 INTERVIEW BOT - FEATURE DEMO")
    print("="*70)
    print("\nFeatures Added:")
    print("1. ✓ Clear 'Interviewer:' and 'Interviewee:' labels in all outputs")
    print("2. ✓ New ManualInterview option for user-entered questions")
    print("\nConnecting to server at localhost:50051...")
    
    try:
        with grpc.insecure_channel('localhost:50051') as channel:
            stub = interview_pb2_grpc.InterviewBotStub(channel)
            print("✅ Connected!\n")
            
            # Test improved clarity
            success1 = test_unary_with_clarity(stub)
            time.sleep(1)
            
            # Test manual interview
            success2 = test_manual_interview_demo(stub)
            
            if success1 and success2:
                print("\n" + "="*70)
                print("✨ DEMO COMPLETED SUCCESSFULLY!")
                print("="*70)
                print("\n📚 Summary of Changes:")
                print("  • All outputs now clearly show '👨‍💼 INTERVIEWER' and '👤 INTERVIEWEE'")
                print("  • New Menu Option 8: Manual Interview with user-entered Q&A")
                print("  • Server handles ManualInterview RPC with bidirectional streaming")
                print("  • All 4 RPC patterns + 3 additional services + 1 new manual service")
                print("\n💡 Try running: python interview_client.py")
                print("   Then select option 8 to try the manual interview feature!")
                print("="*70 + "\n")
            
    except grpc.RpcError as e:
        print(f"❌ Server error: {e.code()}: {e.details()}")
        print("💡 Make sure the server is running: python interview_server.py")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
