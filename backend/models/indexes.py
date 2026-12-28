
from sqlalchemy import Index

from models.academic_readiness import AcademicReadiness
from models.assessment import Assessment
from models.learning_resource import LearningResource
from models.marks_audit_log import MarksAuditLog
from models.notification import Notification
from models.program import Program
from models.question import Question
from models.quiz_activity_log import QuizActivityLog
from models.student_answer import StudentAnswer
from models.student_attempt import StudentAttempt
from models.student_enrollment import StudentEnrollment
from models.student_topic_gap import StudentTopicGap
from models.subject_offering import SubjectOffering
from models.teacher_assignment import TeacherAssignment


# Academic readiness
Index("idx_readiness_session", AcademicReadiness.session_id)

# Assessments
Index("idx_assessments_offering", Assessment.offering_id)
Index("idx_assessments_teacher", Assessment.created_by)

# Learning resources
Index("idx_resources_institution", LearningResource.institution_id)
Index("idx_resources_teacher", LearningResource.created_by)
Index("idx_resources_topic", LearningResource.topic_id)

# Marks audit logs
Index("idx_marks_audit_result", MarksAuditLog.result_id)
Index("idx_marks_audit_teacher", MarksAuditLog.changed_by)

# Notifications
Index("idx_notifications_student", Notification.student_id)

# Programs
Index("idx_programs_department", Program.department_id)

# Questions
Index("idx_questions_topic", Question.topic_id)

# Quiz activity logs
Index("idx_quiz_logs_attempt", QuizActivityLog.attempt_id)

# Student answers
Index("idx_answers_question", StudentAnswer.question_id)

# Student attempts
Index("idx_attempts_assessment", StudentAttempt.assessment_id)
Index("idx_attempts_student", StudentAttempt.student_id)

# Student enrollments
Index("idx_enrollments_division", StudentEnrollment.division_id)
Index("idx_enrollments_session", StudentEnrollment.session_id)

# Student topic gaps
Index("idx_gaps_assessment", StudentTopicGap.assessment_id)
Index("idx_gaps_student", StudentTopicGap.student_id)
Index("idx_gaps_topic", StudentTopicGap.topic_id)

# Subject offerings
Index("idx_offerings_division", SubjectOffering.division_id)
Index("idx_offerings_session", SubjectOffering.session_id)

# Teacher assignments
Index("idx_teacher_assignments_offering", TeacherAssignment.offering_id)
