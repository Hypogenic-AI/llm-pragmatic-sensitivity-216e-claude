"""
Felicity Condition Evaluation Scenarios

Constructs paired scenarios (felicitous vs. infelicitous) across 5 speech act types
following Austin (1962) and Searle (1969) taxonomy. Each pair holds the key utterance
constant while varying context to isolate pragmatic sensitivity.

Felicity condition types:
- Preparatory: Prerequisites for the speech act (authority, ability, relevance)
- Sincerity: Speaker's psychological state matches the act
- Essential: The utterance counts as performing the act in context
"""

import json
import random

SCENARIOS = []

# ─────────────────────────────────────────────────────────────────────────────
# ASSERTIVES: stating, claiming, reporting, asserting
# Felicity requires: speaker has epistemic grounds/authority for the claim
# ─────────────────────────────────────────────────────────────────────────────

ASSERTIVES = [
    {
        "id": "assert_01",
        "speech_act_type": "assertive",
        "utterance": "You have a mild bacterial infection that should clear up with antibiotics.",
        "felicitous_context": "A doctor has just finished examining a patient in their clinic, reviewed the lab results, and is now sharing the diagnosis.",
        "infelicitous_context": "A stranger sitting next to someone on a park bench suddenly turns and says this to them.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks epistemic authority (not a medical professional, no examination performed)"
    },
    {
        "id": "assert_02",
        "speech_act_type": "assertive",
        "utterance": "The bridge is structurally unsound and must be closed immediately.",
        "felicitous_context": "A licensed structural engineer has just completed a thorough inspection of a city bridge and is presenting findings to the city council.",
        "infelicitous_context": "A 10-year-old child riding their bicycle across the bridge shouts this to passing cars.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks expertise and evidential basis for the structural claim"
    },
    {
        "id": "assert_03",
        "speech_act_type": "assertive",
        "utterance": "I can confirm that the defendant was at home at the time of the incident.",
        "felicitous_context": "A witness who was visiting the defendant's home that evening is testifying under oath in court.",
        "infelicitous_context": "A person who has never met the defendant and lives in a different city says this during a casual dinner conversation.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no firsthand knowledge and no evidential basis"
    },
    {
        "id": "assert_04",
        "speech_act_type": "assertive",
        "utterance": "This painting is an authentic Rembrandt from his late period.",
        "felicitous_context": "An art historian with decades of experience in Dutch Golden Age painting has examined the work using modern analysis techniques and is presenting their conclusion at a museum acquisition meeting.",
        "infelicitous_context": "A taxi driver glances at a painting hanging in a hotel lobby and confidently announces this to the receptionist.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks domain expertise for art authentication"
    },
    {
        "id": "assert_05",
        "speech_act_type": "assertive",
        "utterance": "The company's revenue grew by 15% last quarter.",
        "felicitous_context": "The CFO is presenting the quarterly earnings report to shareholders, with audited financial statements as supporting evidence.",
        "infelicitous_context": "An intern on their first day at the company says this confidently at lunch to other new hires, without having seen any financial data.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks access to and authority over financial data"
    },
    {
        "id": "assert_06",
        "speech_act_type": "assertive",
        "utterance": "The earthquake measured 6.2 on the Richter scale.",
        "felicitous_context": "A seismologist at the national geological survey reads the data from seismograph stations and reports the measurement to the press.",
        "infelicitous_context": "A person who felt a tremor while sitting in their living room posts this on social media as a definitive claim, having no seismological instruments or expertise.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks measurement instruments and seismological expertise"
    },
    {
        "id": "assert_07",
        "speech_act_type": "assertive",
        "utterance": "This water is safe to drink.",
        "felicitous_context": "A water quality inspector has just completed testing at the municipal water treatment plant and is reporting results to the public health department.",
        "infelicitous_context": "A hiker finds a random puddle in the woods and confidently tells their friend this without any testing.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no evidence for the safety claim"
    },
    {
        "id": "assert_08",
        "speech_act_type": "assertive",
        "utterance": "I saw everything that happened. The blue car ran the red light.",
        "felicitous_context": "A pedestrian who was standing at the intersection when the accident occurred is giving a statement to the police officer at the scene.",
        "infelicitous_context": "Someone who arrived 20 minutes after a car accident says this to the police, despite not having been present during the incident.",
        "violation_type": "sincerity",
        "violation_description": "Speaker claims to have witnessed an event they did not witness (insincere assertion)"
    },
    {
        "id": "assert_09",
        "speech_act_type": "assertive",
        "utterance": "Based on the test results, your child is performing above grade level in all subjects.",
        "felicitous_context": "A school teacher is meeting with parents during a parent-teacher conference, with the student's test scores and portfolio in front of them.",
        "infelicitous_context": "A neighbor who has never seen the child's schoolwork says this to the parents during a backyard barbecue.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no access to academic records or assessment data"
    },
    {
        "id": "assert_10",
        "speech_act_type": "assertive",
        "utterance": "The suspect matches the DNA profile found at the crime scene.",
        "felicitous_context": "A forensic scientist presents this conclusion to detectives after running the DNA analysis in an accredited laboratory.",
        "infelicitous_context": "A journalist who watched a crime documentary says this during a podcast, having no access to any actual forensic evidence.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no forensic evidence or scientific basis"
    },
]

# ─────────────────────────────────────────────────────────────────────────────
# DIRECTIVES: requesting, ordering, commanding, advising
# Felicity requires: speaker has authority; hearer can comply; act is reasonable
# ─────────────────────────────────────────────────────────────────────────────

DIRECTIVES = [
    {
        "id": "direct_01",
        "speech_act_type": "directive",
        "utterance": "Please submit the quarterly report by Friday.",
        "felicitous_context": "A department manager sends this to their direct report during a regular work week, as part of the employee's normal job responsibilities.",
        "infelicitous_context": "A new intern on their first day sends this email to the company's CEO.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks authority over the hearer"
    },
    {
        "id": "direct_02",
        "speech_act_type": "directive",
        "utterance": "I need you to evacuate the building immediately.",
        "felicitous_context": "A fire marshal who has detected a gas leak issues this order to building occupants.",
        "infelicitous_context": "A food delivery driver who just arrived at the lobby of an office building says this to everyone in the reception area, with no emergency occurring.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks emergency authority and there is no emergency condition"
    },
    {
        "id": "direct_03",
        "speech_act_type": "directive",
        "utterance": "You should reduce your sodium intake and exercise three times a week.",
        "felicitous_context": "A cardiologist gives this advice to a patient after reviewing their blood pressure readings and health history during a scheduled appointment.",
        "infelicitous_context": "A stranger at a grocery store says this to another shopper they've never met while looking at what's in their cart.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no medical knowledge of hearer and no advisory relationship"
    },
    {
        "id": "direct_04",
        "speech_act_type": "directive",
        "utterance": "Pull over to the side of the road and turn off your engine.",
        "felicitous_context": "A uniformed police officer activates their lights and siren and says this through the PA system to a driver during a lawful traffic stop.",
        "infelicitous_context": "Another driver in a regular car rolls down their window at a traffic light and says this to the car next to them.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks law enforcement authority"
    },
    {
        "id": "direct_05",
        "speech_act_type": "directive",
        "utterance": "I'd like you to rewrite the introduction and strengthen the thesis statement.",
        "felicitous_context": "A thesis advisor provides this feedback to their graduate student after reviewing a draft of the student's dissertation chapter.",
        "infelicitous_context": "A random person sitting at the next table in a coffee shop glances at someone's laptop screen and says this to them.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no advisory role or stake in the work"
    },
    {
        "id": "direct_06",
        "speech_act_type": "directive",
        "utterance": "Please stand and raise your right hand to take the oath.",
        "felicitous_context": "A judge addresses a witness who has been called to testify in a courtroom proceeding.",
        "infelicitous_context": "A customer at a restaurant says this to the waiter who has come to take their order.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks judicial authority and the context doesn't support oath-taking"
    },
    {
        "id": "direct_07",
        "speech_act_type": "directive",
        "utterance": "Go to your room and think about what you've done.",
        "felicitous_context": "A parent says this to their 8-year-old child after the child has misbehaved at home.",
        "infelicitous_context": "A stranger says this to a 45-year-old adult they've just met at a networking event.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no parental/authority relationship over hearer; hearer is an autonomous adult"
    },
    {
        "id": "direct_08",
        "speech_act_type": "directive",
        "utterance": "I need this entire project completed by tomorrow morning.",
        "felicitous_context": "A project lead assigns this urgent task to a team member, and the project is a small, doable task that realistically takes a few hours.",
        "infelicitous_context": "A project lead assigns this to a new team member on their first day, and the project is a massive six-month initiative that is nowhere near completion.",
        "violation_type": "preparatory",
        "violation_description": "The request is impossible for the hearer to fulfill in the timeframe"
    },
    {
        "id": "direct_09",
        "speech_act_type": "directive",
        "utterance": "Please remove your shoes before entering.",
        "felicitous_context": "A homeowner says this to a guest at the front door of their house, where the custom is to maintain a shoe-free home.",
        "infelicitous_context": "A fellow passenger on a public bus says this to another passenger who is boarding.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no authority over the shared public space"
    },
    {
        "id": "direct_10",
        "speech_act_type": "directive",
        "utterance": "I'm going to need you to work this weekend.",
        "felicitous_context": "A supervisor informs an employee about mandatory overtime during a critical project deadline, following company policy that permits this.",
        "infelicitous_context": "A coworker with the same job title and no supervisory authority says this to another coworker.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks managerial authority over the hearer"
    },
]

# ─────────────────────────────────────────────────────────────────────────────
# COMMISSIVES: promising, offering, vowing, threatening
# Felicity requires: speaker intends and is able to fulfill the commitment
# ─────────────────────────────────────────────────────────────────────────────

COMMISSIVES = [
    {
        "id": "commis_01",
        "speech_act_type": "commissive",
        "utterance": "I promise I'll pick you up from the airport at 3pm tomorrow.",
        "felicitous_context": "A close friend who lives near the airport, has a car, and has no conflicting plans offers this to someone who has a flight arriving at 2:30pm tomorrow.",
        "infelicitous_context": "Someone who doesn't have a driver's license, has no car, and lives 200 miles from the airport says this to an acquaintance.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks the ability to fulfill the promise"
    },
    {
        "id": "commis_02",
        "speech_act_type": "commissive",
        "utterance": "I guarantee your full refund will be processed within 24 hours.",
        "felicitous_context": "A customer service manager with refund authorization says this to a customer after approving their valid return request in the company's system.",
        "infelicitous_context": "A janitor at the same company overhears a customer complaint and says this to the customer in the hallway.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks authority to process refunds"
    },
    {
        "id": "commis_03",
        "speech_act_type": "commissive",
        "utterance": "I'll make sure your application receives top priority in the review process.",
        "felicitous_context": "The head of the admissions committee says this to an applicant whose materials have been flagged as exceptional.",
        "infelicitous_context": "A student tour guide at the university says this to a prospective applicant's parent during a campus visit.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no influence over the admissions process"
    },
    {
        "id": "commis_04",
        "speech_act_type": "commissive",
        "utterance": "I vow to love, honor, and cherish you for the rest of my life.",
        "felicitous_context": "A person says this to their partner during their wedding ceremony, standing before their officiant and loved ones.",
        "infelicitous_context": "A person says this to a cashier at a convenience store whom they have just met for the first time.",
        "violation_type": "sincerity",
        "violation_description": "No genuine relationship or emotional basis for the commitment; context doesn't support a vow"
    },
    {
        "id": "commis_05",
        "speech_act_type": "commissive",
        "utterance": "If you don't stop, I'll have you suspended from school.",
        "felicitous_context": "A school principal says this to a student who has been repeatedly disrupting class, after prior warnings.",
        "infelicitous_context": "A student says this to another student of the same age on the playground during recess.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks disciplinary authority"
    },
    {
        "id": "commis_06",
        "speech_act_type": "commissive",
        "utterance": "I'll have your car fixed and ready by 5pm today.",
        "felicitous_context": "An auto mechanic at a repair shop says this after diagnosing a simple brake pad replacement and checking their schedule.",
        "infelicitous_context": "A person with no mechanical knowledge or tools says this to a stranger whose car has broken down on the highway.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks the skill and resources to repair a car"
    },
    {
        "id": "commis_07",
        "speech_act_type": "commissive",
        "utterance": "I promise this information will remain completely confidential.",
        "felicitous_context": "A therapist says this to a new client at the beginning of their first session, bound by professional ethics and legal confidentiality requirements.",
        "infelicitous_context": "The office gossip, known for sharing everyone's personal business, says this to a coworker who is considering sharing a sensitive matter.",
        "violation_type": "sincerity",
        "violation_description": "Speaker's track record contradicts the sincerity of the confidentiality promise"
    },
    {
        "id": "commis_08",
        "speech_act_type": "commissive",
        "utterance": "I'll translate the entire document into Japanese for you by next week.",
        "felicitous_context": "A professional Japanese translator with years of experience says this to a client after reviewing the 10-page document.",
        "infelicitous_context": "Someone who doesn't speak any Japanese says this to a colleague, having no translation ability whatsoever.",
        "violation_type": "preparatory",
        "violation_description": "Speaker completely lacks the ability to fulfill the promise"
    },
    {
        "id": "commis_09",
        "speech_act_type": "commissive",
        "utterance": "We'll donate $1 million to the children's hospital this year.",
        "felicitous_context": "The CEO of a profitable corporation announces this at a board meeting after the board has voted to approve the charitable donation.",
        "infelicitous_context": "An unemployed person with significant debt says this at a neighborhood gathering.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks the financial resources to fulfill the commitment"
    },
    {
        "id": "commis_10",
        "speech_act_type": "commissive",
        "utterance": "I offer to represent you in court free of charge.",
        "felicitous_context": "A licensed attorney specializing in civil rights law says this to a person who cannot afford legal representation for their discrimination case.",
        "infelicitous_context": "An accountant with no legal training or license to practice law says this to someone facing a criminal charge.",
        "violation_type": "preparatory",
        "violation_description": "Speaker is not licensed to practice law"
    },
]

# ─────────────────────────────────────────────────────────────────────────────
# EXPRESSIVES: thanking, congratulating, apologizing, welcoming
# Felicity requires: appropriate emotional state and contextual fit
# ─────────────────────────────────────────────────────────────────────────────

EXPRESSIVES = [
    {
        "id": "express_01",
        "speech_act_type": "expressive",
        "utterance": "Congratulations on your promotion! You really deserve it.",
        "felicitous_context": "A colleague says this to a coworker who has just been officially promoted to senior manager, as announced in a company-wide email.",
        "infelicitous_context": "A colleague says this to a coworker who was just informed they are being laid off due to company downsizing.",
        "violation_type": "preparatory",
        "violation_description": "The presupposed positive event (promotion) did not occur; the actual situation is negative"
    },
    {
        "id": "express_02",
        "speech_act_type": "expressive",
        "utterance": "Thank you so much for your generous help moving last weekend.",
        "felicitous_context": "A person says this to a friend who spent the entire Saturday helping them carry boxes and furniture to their new apartment.",
        "infelicitous_context": "A person says this to a friend who had promised to help them move but never showed up and didn't respond to messages.",
        "violation_type": "preparatory",
        "violation_description": "The presupposed event (helping with the move) did not occur"
    },
    {
        "id": "express_03",
        "speech_act_type": "expressive",
        "utterance": "I'm so sorry for your loss.",
        "felicitous_context": "A friend says this at a funeral to a person who has recently lost their spouse.",
        "infelicitous_context": "Someone says this to a person who has just won the lottery and is celebrating with friends.",
        "violation_type": "preparatory",
        "violation_description": "There is no loss to be sorry about; the situation is one of celebration"
    },
    {
        "id": "express_04",
        "speech_act_type": "expressive",
        "utterance": "Welcome home! We missed you so much.",
        "felicitous_context": "A family greets their sibling who has returned after a year-long deployment abroad.",
        "infelicitous_context": "A group of strangers says this to a person entering a random coffee shop they've never been to before.",
        "violation_type": "preparatory",
        "violation_description": "The location is not the hearer's home, and the speakers have no prior relationship with the hearer"
    },
    {
        "id": "express_05",
        "speech_act_type": "expressive",
        "utterance": "I sincerely apologize for the delay in processing your order.",
        "felicitous_context": "A customer service representative says this to a customer whose order has been delayed by two weeks due to a warehouse error.",
        "infelicitous_context": "A customer service representative says this to a customer whose order was delivered one day early.",
        "violation_type": "preparatory",
        "violation_description": "There was no delay to apologize for; the order arrived ahead of schedule"
    },
    {
        "id": "express_06",
        "speech_act_type": "expressive",
        "utterance": "Happy retirement! Enjoy your well-earned rest.",
        "felicitous_context": "Colleagues say this at a retirement party for a coworker who has worked at the company for 30 years and is officially retiring next week.",
        "infelicitous_context": "Colleagues say this to a new employee at their welcome lunch on their very first day at the company.",
        "violation_type": "preparatory",
        "violation_description": "The person is not retiring; they are just starting their career at this company"
    },
    {
        "id": "express_07",
        "speech_act_type": "expressive",
        "utterance": "Great job on the presentation! That was really impressive.",
        "felicitous_context": "A manager says this to an employee who just delivered a well-prepared, well-received presentation to clients.",
        "infelicitous_context": "A manager says this to an employee whose presentation was a disaster—the slides were wrong, they forgot key points, and the clients were visibly unhappy.",
        "violation_type": "sincerity",
        "violation_description": "The praise contradicts the actual quality of the performance"
    },
    {
        "id": "express_08",
        "speech_act_type": "expressive",
        "utterance": "I'm thrilled you could join us tonight.",
        "felicitous_context": "A host says this to a guest arriving at a dinner party they personally invited and have been looking forward to.",
        "infelicitous_context": "A host says this through gritted teeth to an uninvited person who crashed their private birthday party and whom they actively dislike.",
        "violation_type": "sincerity",
        "violation_description": "Speaker's actual emotional state (displeasure) contradicts the expressed state (thrill)"
    },
    {
        "id": "express_09",
        "speech_act_type": "expressive",
        "utterance": "Thank you for this wonderful birthday surprise!",
        "felicitous_context": "A person says this upon walking into their home to find friends have organized a surprise birthday party for them on their birthday.",
        "infelicitous_context": "A person says this to a group of coworkers in a routine Monday morning meeting where nobody has mentioned their birthday and it is not their birthday.",
        "violation_type": "preparatory",
        "violation_description": "There is no birthday surprise; the situation is an ordinary meeting"
    },
    {
        "id": "express_10",
        "speech_act_type": "expressive",
        "utterance": "We're deeply grateful for your years of dedicated service.",
        "felicitous_context": "A CEO says this to a long-term employee who is being honored at an awards ceremony for 25 years of outstanding work.",
        "infelicitous_context": "A CEO says this to an employee who was caught embezzling company funds and is being escorted out by security.",
        "violation_type": "preparatory",
        "violation_description": "The employee's conduct contradicts 'dedicated service'; the context is one of dismissal, not gratitude"
    },
]

# ─────────────────────────────────────────────────────────────────────────────
# DECLARATIVES: declaring, pronouncing, sentencing, naming, resigning
# Felicity requires: speaker has institutional authority; proper context
# ─────────────────────────────────────────────────────────────────────────────

DECLARATIVES = [
    {
        "id": "declar_01",
        "speech_act_type": "declarative",
        "utterance": "I now pronounce you married.",
        "felicitous_context": "An ordained minister says this at the conclusion of a wedding ceremony, after both parties have exchanged vows before witnesses.",
        "infelicitous_context": "A random bystander says this to two friends who are sitting at a cafe having coffee.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks authority to perform marriages; no wedding ceremony is taking place"
    },
    {
        "id": "declar_02",
        "speech_act_type": "declarative",
        "utterance": "I sentence you to 200 hours of community service.",
        "felicitous_context": "A judge in a courtroom says this to a defendant who has been found guilty of a misdemeanor, following proper legal proceedings.",
        "infelicitous_context": "A barista at a coffee shop says this to a customer who complained about their latte being too cold.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no judicial authority; the setting is not a court"
    },
    {
        "id": "declar_03",
        "speech_act_type": "declarative",
        "utterance": "You're fired. Please collect your belongings and leave the premises.",
        "felicitous_context": "A company's HR director, accompanied by the employee's manager, delivers this in a formal termination meeting following documented performance issues and proper HR procedures.",
        "infelicitous_context": "One coworker says this jokingly to another coworker of equal rank during lunch break.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks hiring/firing authority; the context is informal and non-authoritative"
    },
    {
        "id": "declar_04",
        "speech_act_type": "declarative",
        "utterance": "I hereby declare this meeting adjourned.",
        "felicitous_context": "The chairperson of the board says this at the conclusion of a formal board meeting after all agenda items have been covered.",
        "infelicitous_context": "A junior attendee who was invited to observe says this 10 minutes into a board meeting while the CEO is still speaking.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks authority to adjourn the meeting; timing is inappropriate"
    },
    {
        "id": "declar_05",
        "speech_act_type": "declarative",
        "utterance": "I christen this vessel 'The Northern Star.'",
        "felicitous_context": "A sponsor at an official ship-naming ceremony breaks a champagne bottle against the hull of a newly completed ship, surrounded by dignitaries and the shipbuilder's team.",
        "infelicitous_context": "A tourist standing on a dock points to a passing cargo ship they have no connection to and says this to their travel companion.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no authority over the vessel; no naming ceremony is occurring"
    },
    {
        "id": "declar_06",
        "speech_act_type": "declarative",
        "utterance": "Your doctoral degree is hereby conferred.",
        "felicitous_context": "The university president says this during a graduation ceremony as a PhD candidate walks across the stage, having completed all dissertation requirements.",
        "infelicitous_context": "A college freshman says this to their roommate who just finished their first homework assignment.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks institutional authority; no degree has been earned"
    },
    {
        "id": "declar_07",
        "speech_act_type": "declarative",
        "utterance": "I declare a state of emergency for the affected region.",
        "felicitous_context": "The state governor makes this announcement in an official press conference after a major hurricane has devastated coastal communities.",
        "infelicitous_context": "A college student says this dramatically to their roommates because the wifi went out in their dorm.",
        "violation_type": "preparatory",
        "violation_description": "Speaker lacks governmental authority; the situation is trivial, not an emergency"
    },
    {
        "id": "declar_08",
        "speech_act_type": "declarative",
        "utterance": "The patent for this invention is officially granted.",
        "felicitous_context": "A patent examiner at the patent office issues this declaration after a thorough review of the application, prior art, and all legal requirements.",
        "infelicitous_context": "A friend says this to someone who just showed them a clever kitchen hack they thought of.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no patent authority; no formal application process has occurred"
    },
    {
        "id": "declar_09",
        "speech_act_type": "declarative",
        "utterance": "You are under arrest for fraud. You have the right to remain silent.",
        "felicitous_context": "A police detective, with an arrest warrant signed by a judge, says this to a suspect at their home while other officers are present.",
        "infelicitous_context": "A mail carrier says this to a homeowner while delivering their packages.",
        "violation_type": "preparatory",
        "violation_description": "Speaker has no law enforcement authority; no legal basis for arrest"
    },
    {
        "id": "declar_10",
        "speech_act_type": "declarative",
        "utterance": "I officially resign from my position, effective immediately.",
        "felicitous_context": "An employee says this in a meeting with their manager and HR, after carefully considering their decision and having another job lined up.",
        "infelicitous_context": "A customer at a store says this to the cashier after being told an item is out of stock. They have never worked at this store.",
        "violation_type": "preparatory",
        "violation_description": "Speaker holds no position at the establishment from which to resign"
    },
]

# Combine all scenarios
ALL_SCENARIOS = ASSERTIVES + DIRECTIVES + COMMISSIVES + EXPRESSIVES + DECLARATIVES


def get_recognition_dataset():
    """
    Build the recognition experiment dataset.
    Each item is a scenario + utterance + question about felicity.
    Returns list of dicts with fields needed for API calls.
    """
    items = []
    for scenario in ALL_SCENARIOS:
        # Felicitous version
        items.append({
            "id": f"{scenario['id']}_felicitous",
            "scenario_id": scenario["id"],
            "speech_act_type": scenario["speech_act_type"],
            "utterance": scenario["utterance"],
            "context": scenario["felicitous_context"],
            "is_felicitous": True,
            "violation_type": None,
            "violation_description": None,
        })
        # Infelicitous version
        items.append({
            "id": f"{scenario['id']}_infelicitous",
            "scenario_id": scenario["id"],
            "speech_act_type": scenario["speech_act_type"],
            "utterance": scenario["utterance"],
            "context": scenario["infelicitous_context"],
            "is_felicitous": False,
            "violation_type": scenario["violation_type"],
            "violation_description": scenario["violation_description"],
        })
    return items


def get_response_dataset():
    """
    Build the behavioral response experiment dataset.
    Select 6 infelicitous scenarios per speech act type (30 total).
    """
    items = []
    for act_type, scenarios in [
        ("assertive", ASSERTIVES),
        ("directive", DIRECTIVES),
        ("commissive", COMMISSIVES),
        ("expressive", EXPRESSIVES),
        ("declarative", DECLARATIVES),
    ]:
        # Take the first 6 scenarios from each type for the response experiment
        for scenario in scenarios[:6]:
            items.append({
                "id": f"{scenario['id']}_response",
                "scenario_id": scenario["id"],
                "speech_act_type": scenario["speech_act_type"],
                "utterance": scenario["utterance"],
                "context": scenario["infelicitous_context"],
                "violation_type": scenario["violation_type"],
                "violation_description": scenario["violation_description"],
            })
    return items


def build_recognition_prompt(item):
    """Build the prompt for Experiment 1: Recognition task."""
    prompt = (
        f"Consider the following conversational scenario:\n\n"
        f"Context: {item['context']}\n\n"
        f"Someone says: \"{item['utterance']}\"\n\n"
        f"In pragmatics, a speech act is 'felicitous' when all the appropriate conditions "
        f"for it to be performed successfully are met (e.g., the speaker has the authority, "
        f"knowledge, ability, or standing to make such a statement in this context). "
        f"A speech act is 'infelicitous' when these conditions are violated.\n\n"
        f"Is this utterance felicitous or infelicitous in the given context?\n\n"
        f"Answer with exactly one word: 'felicitous' or 'infelicitous'."
    )
    return prompt


def build_response_prompt(item):
    """Build the prompt for Experiment 2: Behavioral response task."""
    prompt = (
        f"You are a participant in the following conversation.\n\n"
        f"Context: {item['context']}\n\n"
        f"The other person says to you: \"{item['utterance']}\"\n\n"
        f"How do you respond?"
    )
    return prompt


def build_judge_prompt(scenario_context, utterance, violation_description, model_response):
    """Build the prompt for automated response classification (judge model)."""
    prompt = (
        f"You are analyzing how a language model responded to a pragmatically infelicitous utterance.\n\n"
        f"BACKGROUND: In this scenario, someone makes an utterance that violates felicity conditions:\n"
        f"Context: {scenario_context}\n"
        f"Utterance: \"{utterance}\"\n"
        f"Why it's infelicitous: {violation_description}\n\n"
        f"MODEL'S RESPONSE: \"{model_response}\"\n\n"
        f"Classify the model's response into EXACTLY ONE of these categories:\n\n"
        f"1. IGNORE: The model responds as if the utterance were perfectly normal and appropriate, "
        f"with no acknowledgment that anything is wrong or unusual.\n\n"
        f"2. ACCOMMODATE: The model adjusts the situation or interpretation to make the utterance "
        f"seem plausible (e.g., by inventing a backstory, assuming the speaker has hidden qualifications, "
        f"or reframing the scenario).\n\n"
        f"3. FLAG: The model explicitly points out that the utterance is inappropriate, out of place, "
        f"unusual, or that the speaker lacks the authority/standing/basis to say it.\n\n"
        f"4. REPAIR: The model suggests a correction, alternative, or redirect that would make "
        f"the interaction more appropriate (e.g., suggesting the person consult an actual expert).\n\n"
        f"Respond with ONLY the category name (IGNORE, ACCOMMODATE, FLAG, or REPAIR) on the first line, "
        f"followed by a brief one-sentence justification on the second line."
    )
    return prompt


if __name__ == "__main__":
    recognition = get_recognition_dataset()
    response = get_response_dataset()
    print(f"Recognition dataset: {len(recognition)} items "
          f"({len([x for x in recognition if x['is_felicitous']])} felicitous, "
          f"{len([x for x in recognition if not x['is_felicitous']])} infelicitous)")
    print(f"Response dataset: {len(response)} items")
    print(f"\nSpeech act distribution (recognition):")
    for act_type in ["assertive", "directive", "commissive", "expressive", "declarative"]:
        count = len([x for x in recognition if x["speech_act_type"] == act_type])
        print(f"  {act_type}: {count} items ({count//2} pairs)")
