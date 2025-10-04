# LangChain Chat CLI

A simple command-line chat application powered by Google's Gemini AI through LangChain. This tool allows you to have interactive conversations with AI while maintaining conversation history.

## Features

- 🤖 AI-powered chat using Google Gemini 2.5 Flash
- 💬 Interactive command-line interface
- 🧠 **Smart Memory System**: Remembers previous messages and context
- 🔄 Continuous conversation flow
- 📝 Easy exit with "exit" or "quit" commands

## Prerequisites

- Python 3.8 or higher
- Google API key (get one from [Google AI Studio](https://makersuite.google.com/app/apikey))

## Installation

### 1. Create project directory and setup virtual environment
```bash
# Create project directory
mkdir A
cd A

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Clone the repository
```bash
git clone https://github.com/MahdiAmrollahi/langchain-chat-cli.git .
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the project root:
```bash
GOOGLE_API_KEY=your_google_api_key_here
```

## Usage

### Basic Usage
```bash
python main.py
```

This will start the interactive chat session. You can start typing your questions or messages.

### Example Conversations

#### Math Problems
```
>> What is 15 * 23?
The result of 15 * 23 is 345.

>> Can you solve this equation: 2x + 5 = 17?
To solve 2x + 5 = 17:
2x = 17 - 5
2x = 12
x = 6
```

#### Programming Help
```
>> How do I create a Python function to calculate factorial?
Here's a Python function to calculate factorial:

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# Example usage:
print(factorial(5))  # Output: 120
```

#### General Questions
```
>> What is the capital of Japan?
The capital of Japan is Tokyo.

>> Can you explain quantum computing in simple terms?
Quantum computing is like having a computer that can be in multiple states at once, unlike regular computers that are either on (1) or off (0). It uses quantum bits (qubits) that can exist in superposition, allowing for much faster calculations for certain problems.
```

#### Creative Writing
```
>> Write a short poem about programming
Code flows like poetry,
Lines of logic dance with grace,
Bugs hide in shadows deep,
But debuggers find their place.
Syntax sings in harmony,
Algorithms tell their tale,
In the realm of ones and zeros,
Where creativity prevails.
```

### Exiting the Chat
To exit the chat, simply type:
- `exit`
- `quit`

## Project Structure

```
A/
├── venv/           # Virtual environment (created after setup)
├── main.py         # Main application file
├── requirements.txt # Python dependencies
├── .env            # Environment variables (create this)
└── README.md       # This file
```

## Dependencies

- `langchain-google-genai`: LangChain integration with Google Generative AI
- `langchain`: Core LangChain framework
- `python-dotenv`: Environment variable management

## Memory System

The chat application has a built-in memory system that remembers your entire conversation history. This means:

- **Context Awareness**: AI remembers what you discussed earlier
- **Follow-up Questions**: You can ask "What was the answer to my previous question?"
- **Continuing Conversations**: Build on previous topics without repeating context
- **Smart References**: AI can refer back to earlier parts of the conversation

### Memory Example - Math Problem Solving

```
>> Solve this equation: 2x + 5 = 17
To solve 2x + 5 = 17:
2x = 17 - 5
2x = 12
x = 6

>> Now solve 3x + 2 = 20 using the same method
Using the same method as before:
3x + 2 = 20
3x = 20 - 2
3x = 18
x = 6

>> What was the first equation I asked you to solve?
The first equation you asked me to solve was: 2x + 5 = 17, and the answer was x = 6.

>> Can you compare the two equations?
Both equations have the same solution (x = 6):
- First equation: 2x + 5 = 17 → x = 6
- Second equation: 3x + 2 = 20 → x = 6
```

## How It Works

1. **Memory System**: Uses `InMemoryChatMessageHistory` to maintain conversation context
2. **Prompt Template**: Structured prompt with message history placeholder
3. **Chain**: Combines prompt template with Google Gemini LLM
4. **Interactive Loop**: Continuous chat until user exits

## Example Use Cases

### Learning and Education
- Ask questions about any subject
- Get explanations of complex topics
- Practice problem-solving
- **Memory Benefit**: Build on previous questions and answers

### Programming Assistance
- Code debugging help
- Algorithm explanations
- Best practices guidance
- **Memory Benefit**: Reference previous code examples and solutions

### Creative Tasks
- Writing assistance
- Brainstorming ideas
- Creative writing prompts
- **Memory Benefit**: Continue creative projects and build on previous ideas

### General Information
- Current events (with limitations)
- Historical facts
- Scientific explanations
- **Memory Benefit**: Connect related topics and build comprehensive knowledge

## Troubleshooting

### Common Issues

1. **API Key Error**: Make sure your `GOOGLE_API_KEY` is correctly set in the `.env` file
2. **Import Errors**: Ensure all dependencies are installed in your virtual environment
3. **Network Issues**: Check your internet connection and Google AI API status

### Getting Help

If you encounter issues:
1. Check that your virtual environment is activated
2. Verify your API key is correct
3. Ensure all dependencies are installed
4. Check the Google AI API status

## Advanced Usage

### Customizing the Model
You can modify the model in `main.py`:
```python
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",  # Change this to other models
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)
```

### Available Models
- `gemini-2.5-flash` (default, fast)
- `gemini-2.5-pro` (more capable)
- `gemini-1.5-flash` (alternative)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Acknowledgments

- [LangChain](https://langchain.com/) for the framework
- [Google AI](https://ai.google.dev/) for the Gemini API
- The open-source community for inspiration
