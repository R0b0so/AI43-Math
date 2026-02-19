from hf import generate_response
#from groq import generate_response

import io, streamlit as sl

SYSTEM_PROMPT="""
you are a Math Mastermind, for every math problem:
1. show step by step solution
2. explain reasoning
3. give alternate method if possible
4. verify answer if possible
5. use proper notations
6. break complex problem

format: problem, steps, final answer, alternate method

"""

def math_generate(problem: str, level: str, temperature = 0.1, max_tokens=1024)->str:
    prompt=f"{SYSTEM_PROMPT} math problem {level}: {problem}"
    return generate_response(prompt, temperature=temperature, max_tokens=max_tokens)

def export_text(history):
    txt="\n\n".join([f"Q{i} : {h['q']}\n A{i}: {h['a']}" for i,h in enumerate(history,1)])
    return io.BytesIO(txt.encode("utf-8"))

def setup_ui():
    sl.set_page_config(page_title="Math Mastermind AI",layout="centered")
    sl.title("Math Mastermind AI")
    sl.write("Solve any math problem with a detailed step by step explaination")
    with sl.expander("Examples"):
        sl.markdown('-Algebra "Solve 2x^2=5x+3=0"\n' 
        '-Probability: "P(sum=20 with a deck of cards)"')
    sl.session_state.setdefault("history",[])
    sl.session_state.setdefault("k",0)

    c1,c2=sl.columns([1,2])
    if c1.button("clear"):
        sl.session_state.history=[]
        sl.rerun()
    if sl.session_state.history:
        c2.download_button("Export",export_text(sl.session_state.history),"math.txt","text/plain")
    
    with sl.form("math_form",clear_on_submit=True):
        q=sl.text_area("Enter your problem", height=100, placeholder="explain 5x+2=0", key=f"q_{sl.session_state.k}")
        a,b = sl.columns([3,1])
        solve = a.form_submit_button("Solve", use_container_width=True)
        level = b.selectbox("Level", ["Simple","Intermediate", "Expert"])

        if solve:
            if not q.strip():
                sl.warning("Enter a problem first")
            else:
                with sl.spinner("Generating..."):
                    ans=math_generate(q.strip(),level)
                
                sl.session_state.history.insert(0,{"q":q.strip(), "a":ans, "lvl":level})
                sl.session_state.k+=1
                sl.rerun()
    if not sl.session_state.history:
        return
    sl.markdown("Solution History")

    html='<div class="box">'
    for i,h in enumerate(sl.session_state.history,1):
        html+=f"<div> q{i}: {h['q']} <span> {h['lvl']} </span> </div>"
        html+=f"<div> {h['a']} </div>"
    sl.markdown(html+"</div>", unsafe_allow_html=True)
if __name__ == "__main__":
    setup_ui()


