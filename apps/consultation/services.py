import logging

from django.conf import settings

logger = logging.getLogger(__name__)


def generate_ai_summary(symptoms: str, diagnosis: str) -> str:
    """
    Generate a structured medical summary from symptoms and diagnosis.
    Uses OpenAI when an API key is configured, otherwise returns a mock summary.
    """
    api_key = getattr(settings, "OPENAI_API_KEY", "")

    if not api_key:
        return _mock_summary(symptoms, diagnosis)

    return _openai_summary(symptoms, diagnosis, api_key)


def _mock_summary(symptoms: str, diagnosis: str) -> str:
    diagnosis_text = diagnosis if diagnosis else "Pending further evaluation"
    return (
        f"**Patient Consultation Summary**\n\n"
        f"**Presenting Symptoms:** {symptoms}\n\n"
        f"**Diagnosis:** {diagnosis_text}\n\n"
        f"**Recommendations:** Follow-up appointment recommended. "
        f"Continue monitoring symptoms and adhere to prescribed treatment plan."
    )


def _openai_summary(symptoms: str, diagnosis: str, api_key: str) -> str:
    try:
        from openai import OpenAI

        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a medical assistant. Given a patient's symptoms "
                        "and diagnosis, produce a concise, structured consultation "
                        "summary with sections: Presenting Symptoms, Diagnosis, "
                        "and Recommendations."
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        f"Symptoms: {symptoms}\n"
                        f"Diagnosis: {diagnosis or 'Not yet determined'}"
                    ),
                },
            ],
            max_tokens=512,
            temperature=0.4,
        )
        return response.choices[0].message.content
    except Exception:
        logger.exception("OpenAI API call failed, falling back to mock summary")
        return _mock_summary(symptoms, diagnosis)
