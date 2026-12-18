# Day 6 Readings

Free reading list, about 80 minutes in total (the optional items add more). Each item is tied to something built on Day 6 in the [day log](../day-log.md#day-6): the [Bedrock Agent Fundamentals](../../02-concepts/bedrock-agent-fundamentals/README.md) lessons and the [Bedrock Travel Planner](../../projects/bedrock-travel-planner/README.md) capstone. It follows the class notes: why agents exist, the agent loop, tools, MCP and A2A, the AWS stack, then setup and safety. Links were picked from memory and could not be checked when this was written; if one has moved, search its title.

---

## 1. What an agent is, and the loop
Strengthens: [01_hello_world_agent.py](../../02-concepts/bedrock-agent-fundamentals/module/01_hello_world_agent.py) and [02_hello_world_langgraph.py](../../02-concepts/bedrock-agent-fundamentals/module/02_hello_world_langgraph.py) (the empty `ai:` line)

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (15 min). The difference between a workflow (fixed steps) and an agent (the model decides), and why to start with the simplest thing that works. Class said "RAG answers questions, agents accomplish goals"; this is the long version.
- [Strands Agents: Agent loop](https://strandsagents.com/latest/documentation/docs/user-guide/concepts/agents/agent-loop/) (6 min). The loop from class in the framework's own words: model reasons, picks a tool, the agent runs it, the result goes back, repeat.
- [LangGraph: Quickstart](https://langchain-ai.github.io/langgraph/agents/agents/) (6 min). The ReAct agent used in lesson 02 and the message list you printed.
- Revisit: [Day 2 readings](day2.md) and [Day 5 readings](day5.md) section 7. You wrote this loop by hand twice; compare it with the three lines of Strands.

## 2. Tools: function, decorator, docstring
Strengthens: [03_function_to_tool.py](../../02-concepts/bedrock-agent-fundamentals/module/03_function_to_tool.py), [04_tip_calculator.py](../../02-concepts/bedrock-agent-fundamentals/module/04_tip_calculator.py) and the "break a docstring" experiment

- [Strands Agents: Python tools](https://strandsagents.com/latest/documentation/docs/user-guide/concepts/tools/python-tools/) (8 min). How `@tool` builds the tool spec from the type hints and the docstring, which is why a vague docstring breaks the agent.
- [Anthropic: Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (12 min). Descriptions written for the model, small focused tools, and clear return values: the "tool docs are the manual" lesson with evidence.
- [Bedrock: Tool use with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) (6 min). The API underneath Strands. Compare its `toolSpec` with the JSON you wrote by hand in `TOOL_DEFS` on Day 5.

## 3. Several tools, pre-built tools and planning
Strengthens: [05_multi_tool_sales.py](../../02-concepts/bedrock-agent-fundamentals/module/05_multi_tool_sales.py), [07_prebuilt_tools.py](../../02-concepts/bedrock-agent-fundamentals/module/07_prebuilt_tools.py), [08_multi_prebuilt_tools.py](../../02-concepts/bedrock-agent-fundamentals/module/08_multi_prebuilt_tools.py) and the system prompt in the capstone

- [Strands Agents Tools (GitHub)](https://github.com/strands-agents/tools) (6 min, skim). The list of community tools (`calculator`, `http_request`, `file_write`, `use_aws` and more) and how each asks for consent.
- [Strands Agents: Prompts](https://strandsagents.com/latest/documentation/docs/user-guide/concepts/agents/prompts/) (5 min). What the system prompt does across every request, as in "check the weather first".
- [Anthropic: Prompting best practices, system prompts](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/system-prompts) (5 min). Why a short role and ordering hint is enough for the travel planner.

## 4. Safety: consent, `use_aws` and credentials
Strengthens: [09_use_aws.py](../../02-concepts/bedrock-agent-fundamentals/module/09_use_aws.py), `BYPASS_TOOL_CONSENT` in lesson 08, and the credential steps in [setup](../../02-concepts/bedrock-agent-fundamentals/README.md#2-aws-credentials)

- [AWS: Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) (10 min). Prefer temporary credentials, never embed keys in code, least privilege. Class's "treat the secret like a password" in the official form.
- [AWS: Configuration and credential file settings](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html) (6 min). What `aws configure` writes to `~/.aws/credentials`, and the order in which environment variables, files and SSO are looked up. This explains "environment variables override `aws configure`".
- [GitHub: Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) (5 min). If a key was ever committed, deleting it later is not enough: revoke it first.
- [AWS: What is IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html) (skim, 4 min). Where the "paste a fresh SSO block" credentials come from and why they expire.

## 5. Amazon Bedrock: models, access and inference profiles
Strengthens: [bedrock_config.py](../../common/bedrock_config.py), [00_check_setup.py](../../02-concepts/bedrock-agent-fundamentals/00_check_setup.py), [01_list_models.py](../../02-concepts/bedrock-agent-fundamentals/01_list_models.py) and [test.py](../../02-concepts/bedrock-agent-fundamentals/module/test.py)

- [Bedrock: What is Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html) (5 min). One managed API in front of Claude, Nova and other models; nothing to host.
- [Bedrock: Inference profiles](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles.html) (6 min). Why model IDs carry a `us.` prefix and what a cross-region profile is.
- [Bedrock: Model lifecycle](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html) (5 min). Active, legacy and end-of-life: the cause of the "end of its life" error and why the model lives in one file.
- [Bedrock: Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html) (6 min). The call in `test.py`; compare it with `client.chat.completions.create` from Day 1.

## 6. Agent protocols and the AWS agent stack
Strengthens: the MCP, A2A and stack sections of [GUIDE.html](../../02-concepts/bedrock-agent-fundamentals/GUIDE.html)

- [Model Context Protocol: Introduction](https://modelcontextprotocol.io/introduction) (6 min). Servers expose tools, resources and prompts; clients discover and call them.
- [A2A protocol: Agent cards](https://a2a-protocol.org/latest/topics/key-concepts/) (6 min). The agent card as a profile other agents read before sending a message.
- [Amazon Bedrock AgentCore: Overview](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) (5 min). The runtime layer from the three-layer stack: where an agent like the travel planner would run in production.

## 7. Class-based and async tools
Strengthens: [10_class_based_tools.py](../../02-concepts/bedrock-agent-fundamentals/module/10_class_based_tools.py) and [11_async_tools.py](../../02-concepts/bedrock-agent-fundamentals/module/11_async_tools.py)

- [Strands Agents: Class-based tools](https://strandsagents.com/latest/documentation/docs/user-guide/concepts/tools/python-tools/) (5 min, same page as section 2). The `@tool` on methods, and sharing one connection through `self`.
- [Python: asyncio, coroutines and tasks](https://docs.python.org/3/library/asyncio-task.html) (10 min, skim). `await asyncio.sleep(2)` versus `time.sleep(2)`, and why three awaits run together but three blocking calls do not.

## 8. Optional

- [AWS: Amazon Nova user guide](https://docs.aws.amazon.com/nova/latest/userguide/what-is-nova.html) (10 min). The cheap default model used in `config.py`.
- [Strands Agents: Observability and traces](https://strandsagents.com/latest/documentation/docs/user-guide/observability-evaluation/observability/) (reference). A better view of the loop than printed messages.
- Revisit: [Day 4 readings](day4.md) sections 1 and 2. The RAG pipeline from class is the same one you built; here it becomes one of an agent's tools.

---

## Questions to keep in mind

1. A chatbot answers once. In your own words, what does an agent keep doing, and when does it stop?
2. In the LangGraph output there is an empty `ai:` line between `human:` and `tool:`. What did the model do there?
3. You change the docstring of `check_server_status` to "Does a thing." and the agent stops calling it. What does that say about where the model gets its information about a tool?
4. Which part of `calculate_tip` lets "15% on $42" and "split between 3" both work without regex, and who does the parameter extraction?
5. In the sales example, nobody wrote "get data, then analyse, then email". Where did the order come from?
6. What do `@tool`, type hints and the docstring each give the agent? Which could you remove most safely, and which least?
7. `BYPASS_TOOL_CONSENT` is set in lesson 08 but not in the others. Why does Strands ask for permission, and when would you want that prompt in production?
8. `use_aws` can change real resources. Which kinds of request would you allow while learning, and in which kind of account?
9. A script worked yesterday and fails today with `ExpiredToken`. Which two commands tell you what credentials are in use?
10. `AWS_ACCESS_KEY_ID` is set in your terminal and you also ran `aws configure`. Which one wins, and how do you check?
11. You get "model version has reached the end of its life". Which file do you edit, and why only one?
12. Why do Claude model IDs on Bedrock start with `us.`, and what happens with the bare ID?
13. Three lookups of 2 seconds finish in about 2 seconds with async tools. What would make them take 6 again?
14. MCP and A2A both connect "agents to things". What is the thing in each case, and what does an agent card describe?
15. Which of the three AWS layers (framework, runtime, models) is Strands, which is Bedrock, and where would you deploy the travel planner?
16. The travel planner's weather and prices are hard-coded. What is the smallest change that makes the weather real, and does the tool's docstring need to change?
17. A key was committed by mistake and removed in the next commit. Is it safe now? What should be done first?

[← Back to main README](../../README.md)
