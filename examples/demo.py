from assesql_feedback import generate_sql_feedback


def main() -> None:
    result = generate_sql_feedback(
        question_text="For each course, list the course name and the number of enrolled students.",
        student_sql=(
            "SELECT c.name, COUNT(*) "
            "FROM courses c JOIN enrollments e ON c.id = e.course_id;"
        ),
        schema_description=(
            "Tables: courses(id, name), enrollments(id, student_id, course_id)."
        ),
        teacher_reference_sql=(
            "SELECT c.name, COUNT(e.student_id) AS student_count "
            "FROM courses c "
            "LEFT JOIN enrollments e ON c.id = e.course_id "
            "GROUP BY c.name;"
        ),
        expected_behavior=(
            "One row per course with the total number of enrolled students. "
            "Courses with zero enrollments should appear with count 0."
        ),
    )

    print("=== Feedback Text ===\n")
    print(result["feedbackText"])

    sections = result.get("sections") or {}
    if sections:
        print("\n=== Detailed Feedback ===")
        for name, text in sections.items():
            print(f"\n--- {name} ---\n{text}")


if __name__ == "__main__":
    main()

