# Research a question, or test an old page

Do this when an answer needs proof, or when you doubt a page. You end with an answer whose facts each link to their source.

![You ask one clear question. The agent searches your sources, the best one first. The answer links each fact. You open the links to test it](../assets/guides/research-a-question.drawio.svg)

1. Make sure that your agent can reach the sources, such as your repository, your wiki or the web. It uses the access that you gave it.
2. Ask one clear question, and say what you need it for:

   > Research which of our services still use Python 3.9, so that we can plan the upgrade

   For an old page, ask this instead:

   > Is docs/deploy.md still right?

3. Read the answer:
   - Several findings give one page: the answer, a picture, and a table with each source.
   - A second file, `<name>.proof.md`, holds the evidence and how sure the agent is.
   - An old page gives a verdict for each claim.
4. Look in the second file for the word UNRESOLVED. It marks what the agent did not manage to prove, and says where it looked.
5. Open the links behind the facts that matter most to you.

## When the agent looks in the wrong place

List your team's sources, and which one to trust for what, in [your own `sources.md`](customize.md#what-each-file-sets).
