
import time
import httpx

API_URL = "http://127.0.0.1:8000/conversations/audit/batch"

def create_conversation(number):
    is_flagged = number % 2 == 0

    messages = [
        {
            "speaker": "customer",
            "text": "I want to know about a loan."
        },
        {
            "speaker": "agent",
            "text": "This call may be recorded."
        }
    ]

    if is_flagged:
        messages.append({
            "speaker": "agent",
            "text": "I guarantee your loan approval."
        })
    else:
        messages.append({
            "speaker": "agent",
            "text": "I can explain the loan application process."
        })

    return {
        "call_id": f"BENCH_{number}",
        "agent_id": f"AGENT_{number % 5}",
        "messages": messages
    }


def run_benchmark():
    print("\nVOICEGUARD PERFORMANCE BENCHMARK")
    print("-" * 45)

    for size in [10, 50, 100]:
        conversations = [
            create_conversation(i + size * 100)
            for i in range(size)
        ]

        start = time.perf_counter()

        response = httpx.post(
            API_URL,
            json={"conversations": conversations},
            timeout=60
        )

        elapsed = time.perf_counter() - start

        response.raise_for_status()
        result = response.json()

        print(f"\nBatch size: {size}")
        print(f"Processed: {result['total_conversations']}")
        print(f"Flagged: {result['flagged_conversations']}")
        print(f"Safe: {result['safe_conversations']}")
        print(f"Execution time: {elapsed:.4f} seconds")
        print(f"Throughput: {size / elapsed:.2f} calls/second")


if __name__ == "__main__":
    run_benchmark()
