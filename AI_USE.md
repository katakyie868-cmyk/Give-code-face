 AI Use 

Platform Used: Lovable (with Google Gemini used for planning and prompt structuring)

---

## Prompt History (In Order)

Prompt 1: `Update the interface so it works step-by-step like my Python terminal program instead of showing every input at once:

Show only the first question and its input box first.
Once I submit that answer, reveal the next question (asking for the company) while keeping my previous answer visible or saved.
Keep all my exact Python calculations, price bands, and warning conditions unchanged.
`
 What it changed:  Changed the form from showing all inputs at once to a sequential, step-by-step flow that asks the first question before revealing the company question..

Prompt 2 :
Bug fix: After I enter and submit the answer to the first question, the app stops letting me type in the next input field. Fix the form state so the second input (asking for the company) is immediately enabled, unlocked, and focused so I can type normally. Do not change any of the calculation rules or conditions.
  
   * What it changed: Fixed a UI bug where the input field became locked/unresponsive after submitting the first question.

Prompt 3: Bug fix: When I enter an invalid amount (like a number below 500) on the first question, the first input gets locked or stuck so I can't edit it, clear it, or try again. Fix this so that:

If the first input fails validation, show my warning/error message and keep the first input box unlocked and editable (or provide a clear/try-again button) so I can immediately type a new number.
Also add a "Reset / Start Over" button at any stage so I can clear my answers and test new inputs easily. Keep all my exact Python calculation rules, thresholds, and warning messages unchanged.`
  
   What it changed: Fixed validation error handling so the first input stays editable after an invalid entry and added a Reset button to test new inputs easily.

Prompt 4:
Bug fix: Right now, if I enter an invalid company name (anything other than VRA or ECG) on the second step, the app still displays the bonus message and shows a partial/broken calculation output. Fix this so it matches my Python program's exact logic:

Only accept VRA or ECG (check capitalization/case-insensitivity the exact same way my Python code does).
If the user enters anything else, do NOT show any bonus or calculation results—only show the exact invalid company error message from my Python script, and keep the company input editable so they can fix it.
Keep all my exact Python calculations, price bands, and conditions unchanged.
  
   * **What it changed:** It cleared the bonus message after someone put a wrong company rather than just displaying the still developing message.
     
Prompt 5:
Update the UI so that even after a successful calculation, both the first input box (amount) and the second input box (company) stay unlocked and editable:

Do not disable or hide the input fields after displaying the result.
If I edit the amount or the company and resubmit (or type a new value), automatically clear the old result/bonus and recalculate using the updated inputs.
Keep all my exact Python calculation rules, price bands, validation checks, and warning messages unchanged.

What it changed: Kept both input fields unlocked and editable after a successful calculation so new test values can be entered and recalculated immediately.

Prompt 6 :
Update the interface with two specific changes while keeping all of my Python calculation rules, price bands, and conditions unchanged:

Immediate Bonus Display & Hide on Error: As soon as the user enters and submits a valid amount in the first step, immediately display the bonus message (matching my Python script) right away—before they even enter the company. However, if they then enter an invalid company name (anything other than VRA or ECG) in the second step, immediately hide/clear the bonus message and show only the invalid company error message.
Top-Left Feedback Menu: Add a clean menu button or icon in the top-left corner of the screen that opens a simple feedback form/modal where users can leave feedback about the app.

What it changed: Restored immediate bonus display right after entering a valid amount (hiding it if an invalid company is entered) and added a top-left feedback menu.
