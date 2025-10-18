from task.app.clients.openai_client import OpenAIClient
from task.app.main import run

# TODO:
#  Try the `temperature` parameter that controls the randomness of the output. It's a parameter for balancing creativity
#  and determinism. Range:
#    - OpenAI = 0.0 to 2.0, Default: 1.0
#    - Anthropic = 0.0 to 1.0, Default: 1.0
#  User massage: Describe the sound that the color purple makes when it's angry


run(
    OpenAIClient(model_name='gpt-4o'),
    print_request=True,  # Switch to False if you do not want to see the request in console
    print_only_content=False,
    temperature=1.0
    # TODO:
    #  Use `temperature` parameter with value in range from 0.0 to 1.0!
    #  (Optional) Use `temperature` parameter with value 2.1 and check what happens
)
