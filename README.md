# Give Your Code a Face
CS 111 Assignment: A Python prepaid electricity calculator with a web frontend built using vibe coding.


* **Name:** Katakyie Yaw Peprah-Agyemang
* **Cohort:** ICIS Cohort D
* **Brief Chosen:** Prepaid Electricity Tariff & Unit Calculator

---

## How to Run main.py

1. Ensure **Python 3** is installed on your computer.
2. Clone or download this repository to your local machine.
3. Open a terminal or command prompt inside the repository folder and run:
   ```bash
   python main.py
 4. Enter a payment amount in GHS (500 or more) and enter your electricity company (VRA or ECG).
   
   App link: https://kt-prepaid-estimator.lovable.app/
   
   | # | Test Scenario & Input | Expected / Python (`main.py`) Output | Live App Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Below 500:** Amount = `300` | Rejects request: `"Sorry, we cannot process this request because your money is less than GHS 500"` | Displays minimum amount error (`GHS 500` required) and blocks calculation | Pass |
| 2 | **Above 500 (ECG):** Amount = `600`, Company = `ECG` | Awards `GHS 60.0` bonus (`660.0` total) and outputs `25080.0` units (`660.0 * 38`) | Displays `GHS 60` bonus and `25,080` units for ECG | Pass |
| 3 | **Minimum + Lowercase `"vra"`:** Amount = `500`, Company = `vra` | Converts `"vra"` to `"VRA"`, awards `GHS 50.0` bonus, and outputs `19250.0` units (`550.0 * 35`) | Accepts lowercase `"vra"`, applies `GHS 50` bonus, and outputs `19,250` units | Pass |
| 4 | **Wrong Company:** Amount = `700`, Company = `FTG` | outputs: `"Still developing the system!, we don't support this company yet"` | Displays unsupported company message for `NEDCo` | Pass |
| 5 | Decimal Above 500 (VRA): Amount = 550.50, Company = VRA | Awards GHS 55.05 bonus (605.55 total) and outputs 21194.25 units (605.55 * 35) | Calculates GHS 55.05 bonus and displays 21,194.25 units | Pass |

   ## Reflection
Honestly, none of the core logic I used in Python changed. I was still able to recognise the GHS 500 minimum, the 10% bonus calculation and the difference between the VRA('35') and ECG('38') unit multiples stayed the same even inside the app.
In the app, it awarded the 10% bonus immediately after the person input the amount but cleared it only if the company input was wrong. However, in VS code, it had already printed the bonus award before the company was input but could not clear it like the app did. I was able to find this out when I did the 4th test. 
The only thing that AI added was a little decorated lightning bolt icon which was not contrary to my code and helped improve the visual appeal that I could not account for.
The target group was the breadwinners of Ghanaian households around all parts of Ghana. Before I could successfully deploy the app, I would want to give direct links the VRA/ECG payment platform so they could also purchase it with convenience.

   
   
