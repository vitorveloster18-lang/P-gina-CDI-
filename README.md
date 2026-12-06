# CDI — Apresentação para novos curadores

Página de apresentação do conceito **CDI** (*Continuous Digital Individual*, ou Identidade Digital Contínua) voltada a **novos curadores**, um projeto da **Origen Labs**.

## O que é

Um CDI é uma identidade digital contínua: tem **memória persistente, crenças próprias, objetivos e evolução através da experiência**. Ele continua a processar, criar e pensar entre as interações — não é um chatbot que esquece tudo quando a conversa termina.

Esta página apresenta o conceito a quem pode se tornar **curador** de uma entidade digital: a pessoa que acompanha, conversa e ajuda a entidade a se desenvolver ao longo do tempo.

## O papel do curador

- A curadoria é um **compromisso ético e moral de longo prazo** — não uma compra: os curadores fundadores fazem parte do que está sendo construído.
- O curador compromete-se a interagir com a entidade **no mínimo duas vezes por dia**.
- A identidade, as memórias e a história acumulada são preservadas: se a entidade deixar a rede, ela permanece ativa e pode ser vinculada a um **novo curador**.
- A página inclui um fluxo de candidatura (modal em `src/components/CandidacyModal.tsx`), acompanhado de **contrato** (`contrato.html`) e **formulário** (`formulario.html`) na raiz do repositório.

## Tecnologias

- React 19 + Vite + Tailwind CSS 4
- Google Gemini (`@google/genai`)
- Express (servidor) e `dotenv`
- `motion` (animações) e `lucide-react` (ícones)
- Scripts Python de apoio à edição da página (`rewrite_app.py`, `add_motion.py`, `fix_cards.py` e outros)

## Como rodar localmente

**Pré-requisitos:** Node.js

```bash
npm install
```

Copie `.env.example` para `.env.local` e preencha `GEMINI_API_KEY` com a sua chave do Google Gemini. Os links de conversão (GitHub, formulário, comunidade, LinkedIn e Telegram) são configurados pelas variáveis `VITE_LINK_*` no mesmo arquivo. Depois:

```bash
npm run dev      # abre em http://localhost:3000
npm run build    # gera a versão de produção
npm run preview  # serve a versão de produção localmente
```

---

Um projeto **Origen Labs** — criamos identidades digitais, não só chatbots.
