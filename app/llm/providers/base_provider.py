from abc import ABC, abstractmethod
class BaseProvider(ABC):
     """
    Abstract base class for all LLM providers.
    """
     @property
     @abstractmethod
     def provider_name(self)-> str:
         pass

     @property
     @abstractmethod
     def model_name(self)-> str:
         pass
     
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