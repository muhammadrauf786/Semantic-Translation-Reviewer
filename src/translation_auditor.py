import argparse
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def audit_translation(source: str, target: str) -> str:
    if not openai:
        return "# Mock Audit\n\n**Note**: OpenAI is not installed.\n\nScore: 8/10\nLooks mostly fine, but missing semantic depth."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "# Mock Audit\n\n**Note**: OPENAI_API_KEY not set.\n\nScore: 8/10\nLooks mostly fine, but missing semantic depth."

    openai.api_key = api_key
    
    sys_prompt = """You are a master linguistic auditor and localization expert.
You will be provided with an original source text and its translation.
Do NOT just check for literal word-for-word accuracy. Analyze:
1. Idiom and cultural localization accuracy.
2. Tone and intent preservation.
3. Grammatical and stylistic fluency in the target language.

Provide a Markdown report including:
- A score out of 10.
- Key strengths.
- Specific flaws or lost nuances.
- A better suggested translation (if applicable).
"""
    
    user_prompt = f"Original Source:\n{source}\n\nTranslated Target:\n{target}"
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=600
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"# Error generating Audit\n{e}"

def main():
    parser = argparse.ArgumentParser(description="Agentic Translation Auditor")
    parser.add_argument("--source", type=str, required=True, help="The original source text")
    parser.add_argument("--target", type=str, required=True, help="The translated text to audit")
    args = parser.parse_args()

    print("[*] Initiating Semantic Translation Audit...")
    print(f"Source: {args.source}")
    print(f"Target: {args.target}\n")
    
    audit_report = audit_translation(args.source, args.target)
    
    print("==================================================")
    print("               AUDIT REPORT")
    print("==================================================")
    print(audit_report)

if __name__ == "__main__":
    main()
