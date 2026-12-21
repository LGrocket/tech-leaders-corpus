"""Word lists and parse helpers used by the format-matched tech vs non-tech comparison (format_matched.py).

Copied unchanged from the earlier exploratory scripts (analysis/narcissism_tests.py, analysis/agency_packet.py and
analysis/lexicons/narcissism_DRAFT.yaml, removed from the tree; see git history, commit ed1525e).
"""
import re

# narcissism_DRAFT.yaml, lemma lists
LEM = {
    "anxiety": {"afraid", "anxiety", "anxious", "fear", "nervous", "panic", "scared", "scary", "stress", "stressful",
                "terrified", "uneasy", "worried", "worry"},
    "mental_states": {"care", "desire", "enjoy", "envy", "fear", "feel", "hate", "hope", "love", "miss", "regret",
                      "resent", "suffer", "want", "wish", "worry"},
}

# narcissism_tests.py
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+|\n+")
PERSON_NOUNS = {"people", "person", "guy", "guys", "man", "men", "woman", "women", "kid", "kids", "child", "children",
                "employee", "employees", "user", "users", "customer", "customers", "founder", "founders", "investor",
                "investors", "friend", "friends", "parent", "parents", "folks", "everyone", "everybody", "somebody",
                "someone", "nobody", "colleague", "colleagues", "engineer", "engineers", "worker", "workers"}
MENTAL_RE = re.compile(r"\b(feel|feels|felt|feeling|want|wants|wanted|wanting|fear|fears|feared|hope|hopes|hoped|"
                       r"worry|worries|worried|wish|wishes|wished|care|cares|cared|love|loves|loved|hate|hates|hated|"
                       r"enjoy|enjoys|enjoyed|suffer|suffers|suffered|desire|desires|resent|resents|envy|envies|"
                       r"miss|misses|missed|regret|regrets|regretted)\b", re.I)


def subj_person(verb):
    subj = [c for c in verb.children if c.dep_ in ("nsubj", "nsubjpass")]
    if not subj:
        return None
    s = subj[0]
    w = s.lower_
    if w in ("i", "we"):
        return "first"
    if w == "you":
        return "second"
    if w in ("he", "she", "they") or s.ent_type_ == "PERSON" or s.lemma_.lower() in PERSON_NOUNS:
        return "third"
    return None


# agency_packet.py
MACHINE = {"ai", "model", "agent", "system", "machine", "robot", "computer", "algorithm", "superintelligence", "agi",
           "gpt", "chatgpt", "claude", "copilot", "intelligence", "llm", "bot", "chatbot", "network"}
HUMAN = {"people", "person", "human", "humanity", "worker", "employee", "kid", "child", "user", "customer", "man",
         "woman", "individual", "student", "everybody", "everyone", "society", "citizen", "doctor", "teacher", "team"}
WORK = {"write", "generate", "do", "help", "build", "replace", "produce", "create", "code", "work", "run", "make",
        "solve", "discover", "design", "automate", "perform", "handle", "manage", "serve", "answer", "invent"}
MANAGE = {"tell", "teach", "hire", "encourage", "treat", "enable", "force", "convince", "replace", "recruit", "empower",
          "attract", "protect", "coach", "lift", "train", "manage", "motivate", "persuade", "fire", "push", "serve",
          "educate", "inspire", "nudge", "control", "displace", "retrain", "reskill", "organize", "lead", "pay"}
