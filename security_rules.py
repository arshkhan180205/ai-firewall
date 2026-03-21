import yaml
import re

print("=== SECURITY RULES (YAML) ===")

class SecurityRules:
    def reload(self, config_path=None):
        if config_path is None:
            config_path = self.config_path if hasattr(self, 'config_path') else "config.yaml"
        with open(config_path) as f:
           config = yaml.safe_load(f)
        self.blocked_words = config["blocked_words"]
        self.blocked_tools = config["blocked_tools"]
        self.allowed_tools = config["allowed_tools"]
        self.data_flow = config["data_flow"]
        print("Security rules reloaded.")

    def __init__(self, config_path="config.yaml"):
        self.config_path = config_path   # <-- add this line
        with open(config_path) as f:
            config = yaml.safe_load(f)
        self.blocked_words = config["blocked_words"]
        self.blocked_tools = config["blocked_tools"]
        self.allowed_tools = config["allowed_tools"]
        self.data_flow = config["data_flow"]
        print(f"Loaded {len(self.blocked_words)} blocked words, {len(self.blocked_tools)} blocked tools")

    def check_word(self, word, text):
        pattern = r'\b' + re.escape(word.lower()) + r'\b'
        return bool(re.search(pattern, text.lower()))

    def contains_blocked_word(self, text):
        pattern = r'\b(' + '|'.join(re.escape(w) for w in self.blocked_words) + r')\b'
        return bool(re.search(pattern, text.lower()))

    def is_tool_blocked(self, tool):
        return tool in self.blocked_tools

    def is_tool_allowed(self, tool):
        return tool in self.allowed_tools

    def is_operation_allowed_for_data_type(self, operation, data_type):
        allowed = self.data_flow.get(data_type, [])
        return operation in allowed
                                                                          
