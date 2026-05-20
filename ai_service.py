# auto-mailer/ai_service.py
import re
from config import Config

class AIService:
    @staticmethod
    def _call_gemini(prompt: str) -> str:
        import google.generativeai as genai
        genai.configure(api_key=Config.GEMINI_API_KEY)
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        return response.text

    @staticmethod
    def _call_groq(prompt: str) -> str:
        from groq import Groq
        client = Groq(api_key=Config.GROQ_API_KEY)
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,  # Lowered to 0.2 to maximize structural discipline and prevent rambling
            max_tokens=600    # Optimized token ceiling for strict efficiency
        )
        return completion.choices[0].message.content or ""

    @classmethod
    def _fetch_ai_response(cls, prompt: str) -> str:
        """Route prompt based on chosen provider."""
        if Config.AI_PROVIDER == "gemini":
            return cls._call_gemini(prompt)
        elif Config.AI_PROVIDER == "groq":
            return cls._call_groq(prompt)
        else:
            raise ValueError(f"Unsupported AI Provider: {Config.AI_PROVIDER}")

    @classmethod
    def generate_assets(cls, user_profile: str, company_name: str, job_description: str):
        """Generates contextual engineering assets derived strictly from the runtime profile data."""
        
        email_prompt = f"""
        You are an expert software engineer drafting a cold application email to a hiring team.
        Sender Profile (YOU): {user_profile}
        Recipient Company: {company_name}
        Job Requirements: {job_description}
        
        Task: Write a highly targeted cold application email under 5 sentences total. Do not use markdown syntax.
        
        CRITICAL DATA BOUNDARIES:
        1. Adapt the pitch, seniority level, and current employment narrative strictly to the details provided in the Sender Profile. Do not invent timelines, specific freelance histories, or background contexts not explicitly mentioned.
        2. Open immediately by bridging a specific technical asset from your profile stack directly to a core operational requirement in their job description.
        3. Structure the email using exactly three distinct blocks separated by clear empty lines:
           - A formal salutation (e.g., Hi Hiring Team,)
           - A single-paragraph high-impact core technical pitch.
           - A professional sign-off displaying the sender's name extracted directly from the profile.
        4. Maintain an objective, peer-to-peer technical tone. Omit conversational filler like "Hope this email finds you well".
        
        Format the response EXACTLY like this:
        Subject: [Optimized technical subject line]
        
        [Salutation]
        
        [Body Paragraph]
        
        [Sign-off]
        """
        
        prep_prompt = f"""
        You are a systems architecture advisor preparing a software developer for a technical evaluation.
        Developer Profile: {user_profile}
        Target Company: {company_name}
        Job Description: {job_description}
        
        Task: Compile a highly optimized, bulleted Markdown Interview Prep Guide map to the scale of the target role.
        
        CRITICAL CONSTRAINTS:
        1. Do not generate conversational intros, general career advice, or summary paragraphs. Move directly to the data points.
        2. Keep the length balanced with the depth of the Job Description payload. If the JD is sparse, keep the guide compact.
        3. Constrain the output strictly to this layout schema:
        
        ### 1. Primary Stack Bottlenecks
        - [List max 2 bullet points identifying engineering constraints common to this stack. Max 10 words per bullet.]
        
        ### 2. Core Talking Points
        - [List max 2 engineering accomplishments from the developer profile that directly mitigate these constraints. Max 15 words per bullet.]
        
        ### 3. Kill-Shot Reverse Questions
        - [Provide exactly 2 engineering-focused architectural questions to ask their technical team during the call.]
        """
        
        print(f"🤖 Querying {Config.AI_PROVIDER.upper()} infrastructure engine...")
        email_raw = cls._fetch_ai_response(email_prompt)
        prep_guide = cls._fetch_ai_response(prep_prompt)
        
        # Parse output safely via regular expressions
        subject_match = re.search(r"Subject:\s*(.*)", email_raw, re.IGNORECASE)
        subject = subject_match.group(1) if subject_match else f"Engineering Application - Developer Core"
        email_body = re.sub(r"Subject:\s*.*", "", email_raw, flags=re.IGNORECASE).strip()
        
        return subject, email_body, prep_guide