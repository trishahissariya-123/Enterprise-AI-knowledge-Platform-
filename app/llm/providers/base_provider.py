from abc import ABC, abstractmethod
class BaseProvider:
     """
    Abstract base class for all LLM providers.
    """

     @abstractmethod
     def generate(self, prompt: str, system_prompt: str | None = None) -> str:
        """
        Generate a response from the LLM.

        Args:
            prompt: User input prompt.

        Returns:
            LLM response as string.
        """
        pass