# SACCO Regulations RAG

Ask a question about Kenya's SACCO laws in plain English and get an answer with
its source.

**Status:** in progress (started January 2027)

## The problem

SACCO rules are spread across long legal documents. Managers, board members and
members need quick answers they can check against the original text.

## How it works

1. **Prepare:** split the documents into short passages and store them as embeddings
2. **Retrieve:** find the passages that best match the question
3. **Generate:** send those passages to a language model, which answers from them
   and cites the source

## Documents

- [Sacco Societies Act](https://new.kenyalaw.org/akn/ke/act/2008/14/eng@2025-06-20)
- [Deposit-taking SACCO regulations](https://new.kenyalaw.org/akn/ke/act/ln/2010/95/eng@2022-12-31)
- [Non-deposit-taking SACCO regulations](https://new.kenyalaw.org/akn/ke/act/ln/2020/82/eng@2022-12-31)

## Tools

| Purpose | Tool |
|---|---|
| Language model | Groq API |
| Embeddings | sentence-transformers |
| Vector store | Chroma |
| Interface | Gradio |

## Progress

- [x] First Groq API call
- [ ] Load, split and store the documents
- [ ] Retrieve the five best passages for a question
- [ ] Generate answers with sources
- [ ] Test on 40 questions with known answers
- [ ] Build the Gradio interface and deploy it

## Setup

You need Python 3 and a free [Groq API key](https://console.groq.com/keys).

```powershell
git clone https://github.com/murayaai/sacco-regulations-assistant.git
cd sacco-regulations-assistant
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the project folder:

```
GROQ_API_KEY=your_key_here
```

Check that it works:

```powershell
python hello_groq.py
```

## Results

Accuracy on the 40 test questions will be added here, including what failed and why.

## Disclaimer

This is a learning project, not legal advice. Always check the original documents.
## License

MIT. See [LICENSE](LICENSE).

## Author

**Wilfred Muraya** | [GitHub](https://github.com/murayaai)
