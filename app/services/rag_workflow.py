from langgraph.graph import StateGraph, END

class RagWorkflow:
    def __init__(self, embedder, store):
        self.embedder = embedder
        self.store = store
        self.chain = self._build()

    def _retrieve(self, state):
        query = state["question"]
        emb = self.embedder.embed(query)

        context = self.store.search(emb)
        state["context"] = context
        return state

    def _answer(self, state):
        ctx = state.get("context", [])
        if ctx:
            state["answer"] = f"I found this: '{ctx[0][:100]}...'"
        else:
            state["answer"] = "Sorry, I don't know."
        return state

    def _build(self):
        workflow = StateGraph(dict)
        workflow.add_node("retrieve", self._retrieve)
        workflow.add_node("answer", self._answer)
        workflow.set_entry_point("retrieve")
        workflow.add_edge("retrieve", "answer")
        workflow.add_edge("answer", END)
        return workflow.compile()

    def ask(self, question: str):
        return self.chain.invoke({"question": question})
