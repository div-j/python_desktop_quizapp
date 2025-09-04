# Quiz Application

A modern, interactive quiz application built with Python using CustomTkinter for a sleek and user-friendly interface.

![Quiz Application](https://img.shields.io/badge/Python-3.7+-blue.svg)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Features

- **Modern UI**: Built with CustomTkinter for a contemporary look and feel
- **Interactive Questions**: Multiple-choice questions with immediate feedback
- **Score Tracking**: Real-time score calculation and display
- **Visual Feedback**: Color-coded feedback for correct/incorrect answers
- **Restart Functionality**: Easy quiz restart without closing the application
- **Responsive Design**: Clean layout that adapts to content

## Screenshots

The application features:
- A welcoming start screen with a prominent "Start Quiz" button
- Question display with four multiple-choice options
- Immediate feedback with green checkmarks for correct answers
- Red error messages showing the correct answer for wrong selections
- Final score display and restart option

## Prerequisites

Before running the application, ensure you have the following installed:

- Python 3.7 or higher
- CustomTkinter library

## Installation

1. **Clone or download** the project files to your local machine

2. **Install required dependencies**:
   ```bash
   pip install customtkinter
   ```

3. **Run the application**:
   ```bash
   python quiz_app.py
   ```

## How to Use

1. **Start the Quiz**: Click the "Start Quiz" button on the main screen
2. **Answer Questions**: Read each question carefully and click on one of the four answer options
3. **View Feedback**: After selecting an answer, you'll see immediate feedback:
   - ✅ Green background with "Correct!" for right answers
   - ❌ Red background showing the correct answer for wrong selections
4. **Navigate**: Click "Next Question" to proceed to the next question
5. **View Results**: After completing all questions, see your final score
6. **Restart**: Click "Restart Quiz" to take the quiz again

## Quiz Content

The current quiz includes 3 questions covering:
- Current world affairs (UN Secretary-General)
- Recent events (2024 Olympics)
- International relations (BRICS membership)

### Sample Questions:
1. Who is the current Secretary-General of the United Nations?
2. Which country hosted the 2024 Summer Olympics?
3. Which African country recently joined BRICS in 2024?

## Customization

### Adding New Questions

To add more questions, edit the `questions` list in `quiz_app.py`:

```python
questions = [
    {
        "question": "Your question here?",
        "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
        "answer": "Correct Option"
    },
    # Add more questions here
]
```

### Styling Customization

The application uses CustomTkinter's theming system. You can modify:

- **Colors**: Change `fg_color`, `hover_color` properties
- **Fonts**: Modify font tuples like `("Arial", 18, "bold")`
- **Dimensions**: Adjust `width`, `height`, `corner_radius` values
- **Layout**: Modify `pady` values for spacing

### Window Configuration

Customize the main window in the app initialization:

```python
app = CTk()
app.title("Your Quiz Title")
app.geometry("500x700")  # Width x Height
```

## File Structure

```
python_apps/
├── quiz_app.py          # Main application file
├── README.md            # This documentation
├── temp_conv_app.py     # Temperature converter app
└── tkinter_intro.py     # Tkinter introduction file
```

## Technical Details

### Dependencies
- **tkinter**: Built-in Python GUI library (StringVar import)
- **customtkinter**: Modern tkinter replacement for better aesthetics

### Key Components
- **CTk**: Main application window
- **CTkLabel**: Text display elements
- **CTkButton**: Interactive buttons with hover effects
- **StringVar**: Variable binding for option selection

### Application Flow
1. Initialize main window and UI components
2. Display start screen
3. Show questions sequentially with option buttons
4. Handle user selection and provide feedback
5. Track score and navigate between questions
6. Display final results with restart option

## Contributing

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Ideas for Enhancement
- Add question categories
- Implement difficulty levels
- Add timer functionality
- Create question database integration
- Add sound effects
- Implement user profiles and high scores

## Troubleshooting

### Common Issues

**ImportError: No module named 'customtkinter'**
```bash
pip install customtkinter
```

**Application doesn't start**
- Ensure Python 3.7+ is installed
- Verify all dependencies are installed
- Check file permissions

**Display issues**
- Try updating CustomTkinter: `pip install --upgrade customtkinter`
- Ensure your system supports the GUI framework

## License

This project is open source and available under the [MIT License](LICENSE).

## Author

Created as a Python GUI application demonstration using CustomTkinter.

## Version History

- **v1.0** - Initial release with basic quiz functionality
- Current features include question display, scoring, and restart capability

---

**Enjoy the quiz! 🧠✨**
