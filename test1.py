def summarize(scores):
    return {
        "total": len(scores),
        "average": sum(scores) / len(scores),
        "highest": max(scores),
        "lowest": min(scores)
    }

students = [75, 88, 92, 60, 71]
result = summarize(students)

for key, value in result.items():
    print(f"{key}: {value}")