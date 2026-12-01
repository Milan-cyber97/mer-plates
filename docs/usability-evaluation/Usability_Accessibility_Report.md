# MER PLATES - Usability and Accessibility Evaluation

## Project Information

- Evaluator: Erika Shrestha
- Date: 1 December 2026
- GitHub Issue: #31
- Platform: Windows desktop application
- Method: Manual usability and accessibility testing

## 1. Introduction

The purpose of this evaluation was to assess the usability,
accessibility and interface consistency of MER PLATES.
The evaluation focused on navigation, readability, error
feedback, keyboard accessibility and window responsiveness.

## 2. Evaluation Results

| ID | Evaluation | Result | Findings |
|---|---|---|---|
| UA01 | Navigation | Pass | Home and restaurant exploration pages were accessible. |
| UA02 | Colour contrast | Visual assessment completed | Main text and buttons were readable, although some secondary text may require improved contrast. |
| UA03 | Interface consistency | Partial pass | The application uses a consistent black and gold theme, but a rating symbol appears incorrectly. |
| UA04 | Error feedback | Pass | Invalid email addresses and incorrect login credentials produce understandable feedback. |
| UA05 | Keyboard accessibility | Partial pass | Tab navigation works between email and password fields but does not reach the sign-in or registration buttons. |
| UA06 | Window resizing | Pass with limitations | Login controls become partially hidden in smaller windows but remain accessible through vertical scrolling. |
| UA07 | Information clarity | Partial pass | Booking history displays Restaurant #5 instead of a meaningful restaurant name. |
| UA08 | Overall user experience | Partial pass | The tested interface is generally understandable but requires accessibility and consistency improvements. |

## 3. Identified Usability Issues

### Keyboard Accessibility

Keyboard navigation is limited to the email and password
fields on the login page. Users who depend on keyboard
navigation may experience difficulty accessing other controls.

Priority: High

### Window Responsiveness

Reducing the application window hides some login controls.
Vertical scrolling allows users to access these controls,
but a more adaptive layout would improve usability.

Priority: Medium

### Restaurant Name Display

The booking history displays a restaurant identifier instead
of its actual name. This reduces information clarity.

Priority: Medium

### Rating Display

A rating symbol appears incorrectly on the restaurant
details interface, affecting visual consistency.

Priority: Low

### Colour Contrast

Some secondary gold text may benefit from improved
contrast and readability. Formal contrast measurements
were not performed.

Priority: Medium

## 4. Recommended Improvements

- Enable keyboard navigation for all interactive controls.
- Provide clear and visible keyboard focus indicators.
- Support keyboard activation of buttons.
- Improve responsive layouts for smaller windows.
- Display meaningful restaurant names in booking history.
- Correct inconsistent rating symbols.
- Measure colour contrast against WCAG 2.2 guidelines.
- Conduct additional screen reader accessibility testing.

## 5. Evaluation Limitations

Testing was conducted manually on a Windows desktop
application. Formal WCAG compliance, screen reader support,
mobile accessibility and measured colour contrast were
not verified.

Some screenshots were reused from the independent functional
testing conducted for Issue #29. Keyboard behaviour and
scrolling were evaluated through manual interaction.

Identified defects remain recommendations for future
development and have not been resolved by this evaluation.

## 6. Conclusion

MER PLATES provides a visually consistent interface with
clear navigation and understandable authentication feedback.
However, the evaluation identified limitations involving
keyboard accessibility, responsive layout and information
clarity.

Addressing these findings would improve the accessibility,
reliability and overall user experience of the application.

## 7. Reference

World Wide Web Consortium (W3C) (2023) Web Content
Accessibility Guidelines (WCAG) 2.2.
Available at: https://www.w3.org/TR/WCAG22/
