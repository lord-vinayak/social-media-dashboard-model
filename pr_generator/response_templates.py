def generate_pr_response(risk_level,emotion):
 if risk_level=='HIGH': return 'We sincerely apologize and are reviewing the issue.'
 if risk_level=='MEDIUM': return 'Thank you for the feedback, we are looking into it.'
 return 'Thank you for reaching out.'
