"""Page copy. Every fact comes from the old Payment Methods or Program FAQ pages, or the Add Funds page in the control panel
(see CONTENT-CHECK.md). Q marks a value Billing still has to confirm."""
Q = '<span class="pm-q">confirm</span>'
HELP = 'https://helpdesk.resellerclub.com/'   # opens a sign-in page, so it is for existing resellers

HERO = {
    'eyebrow': 'Payment methods',
    'title': 'Add funds <mark>your way.</mark>',
    'lead': {'in': 'Pay by card, netbanking or bank transfer. Then use your balance to buy any ResellerClub product.',
             'gl': 'Pay by card, PayPal or wire transfer. Then use your balance to buy any ResellerClub product.'},
    'bubbles': {'in': [('card', 'Cards', 'Visa, Mastercard, RuPay'), ('bank', 'Bank transfer', 'IMPS, RTGS, NEFT')],
                'gl': [('card', 'Cards', 'Visa, Mastercard, Amex'), ('bank', 'Wire transfer', 'In US dollars')]},
    'ticks': [('shield', 'No activation or sign-up fee'), ('undo', 'Unused funds are refundable')],
}

_LEAD = 'Each method has its own transaction fee. For card and PayPal payments, the fee is deducted before the funds reach your balance.'
FEES_LEAD = {'in': _LEAD + ' GST applies to transaction fees.', 'gl': _LEAD}

# Main bank or wire transfer card. 'in' is the India page, 'gl' is the Global page
FEATURE = {
    'in': {'where': 'India', 'tag': 'Lowest fee', 'title': 'IMPS, RTGS or NEFT', 'fee': '0.02%', 'fee_note': 'per transaction (+ 18% GST)',
           'points': ['Pay from your banking app', 'No ticket needed for a receipt', 'IMPS works 24 hours a day, 365 days a year', 'Refunds go back to the same account'], 'link': 'See how it works', 'to': '#bank-transfer'},
    'gl': {'where': 'All countries except India', 'tag': '', 'title': 'Wire transfer', 'fee': '$15', 'fee_note': 'per transfer',
           'points': ['Pay in US dollars from your bank', 'Raise a billing ticket after you pay', 'Credited within 5 working days' + Q], 'link': 'See how it works', 'to': '#bank-transfer'},
}

# name, where it is available, [(country or way of paying, fee)], card logos, note, [(country, name on statement)]
_CARDS = ['Visa', 'Mastercard', 'American Express', 'Discover']
METHODS = {
    'in': [
        ('PayU', 'India', [('Netbanking', '1.95%'), ('Debit card', '1.95%'), ('Credit card', '2.5%')], [], 'UPI and RuPay debit cards are also accepted.' + Q, [('', 'Direct Web Technology Pvt. Ltd. or payu.in/resellerclub')]),
        ('CCAvenue', 'India', [('Netbanking', '2%'), ('Debit card', '2%'), ('Credit card', '2.2%')], [], 'UPI, RuPay debit cards and QR code are also accepted.' + Q, [('', 'www.ccavenue.com/resellerclub')]),
        ('Pay.pw', 'All countries', [('India', '2.7% + ₹6'), ('Other countries', '2.7% + 10¢')], _CARDS, 'Debit or credit card.', [('India', 'RAZ*ResellerClub.com')]),
        ('PayPal', 'All countries, limited in India', [('India, non-Indian clients only', '6% + 25¢'), ('United States', '1.9% + 25¢'), ('Other countries', '2.9% + 25¢')], [], '', [('India', 'PAYPAL *EIGIndia')]),
    ],
    'gl': [
        ('Pay.pw', 'All countries', [('Outside India', '2.7% + 10¢'), ('India', '2.7% + ₹6')], _CARDS, 'Debit or credit card.', [('Outside the United States', 'EIG*ResellerClub')]),
        ('PayPal', 'All countries, limited in India', [('United States', '1.9% + 25¢'), ('Other countries', '2.9% + 25¢'), ('India, non-Indian clients only', '6% + 25¢')], _CARDS, 'Debit or credit card, or PayPal account balance.',
         [('United States', 'PAYPAL NewFoldResellerClub or PAYPAL *PDR Solutions US LLC'), ('Other countries', 'PAYPAL *PDR Solutions US LLC')]),
        ('WebMoney', 'Outside India and Sudan', [('Online wallet', '2.15% + $0.035')], [], '', []),
    ],
}
_CHINA_BRAZIL = [('Alipay', 'China', [('Transaction fee', '1.8% + $0.035')], [], '', []), ('UMPay', 'China', [('Transaction fee', '0.8%')], [], '', []),
                 ('Ebanx', 'Brazil', [('Transaction fee', '2.75%')], [], '', [])]
# Smaller cards for methods that only work somewhere else: title, line under it, cards
MORE = {
    'in': ('Available in other countries', '', [
        ('Wire transfer', 'All countries except India', [('Wire transfer fee', '$15')], [], '', []),
        ('WebMoney', 'Outside India and Sudan', [('Online wallet', '2.15% + $0.035')], [], '', [])] + _CHINA_BRAZIL),
    'gl': ('Available in selected countries', 'GST applies to transaction fees in India.', [
        ('IMPS, RTGS or NEFT', 'India', [('Bank transfer', '0.02%')], [], '', []),
        ('PayU', 'India', [('Netbanking or debit card', '1.95%'), ('Credit card', '2.5%')], [], '', []),
        ('CCAvenue', 'India', [('Netbanking or debit card', '2%'), ('Credit card', '2.2%')], [], '', [])] + _CHINA_BRAZIL),
}

BANK_IN = {
    'eyebrow': 'Bank transfer', 'title': 'Pay by IMPS, RTGS or NEFT.',
    'lead': 'Send money to our bank account from your banking app. You don’t need to raise a ticket or call billing to get a receipt.',
    'steps': [
        ('bank', 'Get our account number', 'Get our Virtual Account Number from your control panel, under <b>Add Funds</b>.'),
        ('payee', 'Add it as a payee', 'Add this as a payee/beneficiary in your banking app.'),
        ('send', 'Transfer the funds', 'Transfer funds to the Virtual Account. Use IMPS for faster credit, 24 hours a day, 365 days a year.'),
        ('wallet', 'Funds are credited', 'Funds will be credited to your account balance. NEFT and RTGS are credited as per banking hours.'),
    ],
}
BANK_GL = {
    'eyebrow': 'Wire transfer', 'title': 'Pay by wire transfer.',
    'lead': 'Send US dollars from your bank to our bank account.',
    'steps': [
        ('bank', 'Copy our bank details', 'Use the bank details shown below.'),
        ('send', 'Send the wire', 'Pay in US dollars. A $15 wire transfer fee applies.' + Q),
        ('ticket', 'Raise a billing ticket', f'<a href="{HELP}">Sign in to our helpdesk</a> and send us your transfer details.'),
        ('wallet', 'Use your balance', 'We confirm the transfer and credit your account within 5 working days.' + Q),
    ],
    # Billing confirmed all of these on 30 December 2026. The three numbers stay out of this public draft
    # until Billing also says they can be shown publicly
    'bank_title': 'Our bank details',
    'bank': [('Currency', 'US dollars (USD)'), ('Beneficiary name', 'PDR Solutions US LLC'),
             ('Beneficiary address', '5335 Gate PKWY Suite 100, Jacksonville, <span style="white-space:nowrap">FL 32256-3071</span>'), ('Bank name', 'Wells Fargo Bank, N.A.'),
             ('Bank address', '420 Montgomery Street, San Francisco, CA 94104, United States of America'),
             ('Account number', None), ('ACH number', None), ('SWIFT code', None)],
    'bank_wait': 'Hidden in this draft',
    'list_title': 'What to include in your ticket',
    'list': ['Reseller username', 'Company name', 'Date of transfer', 'Originating bank', 'Amount transferred', 'Your bank account number'],
}
HELP_BAR = ('Need help with a payment?', 'Connect with our billing team to know more. You will need to sign in to the helpdesk.', 'Sign in to helpdesk')

WITHDRAW = {
    'eyebrow': 'Withdraw funds', 'title': 'Changed your mind? Get your unused funds back.',
    'lead': 'We refund any unused part of your deposit within 14 days of your request.',
    'steps': [
        ('Talk to us first', 'In your control panel, go to <b>Help &gt; Contact Account Manager</b> and tell us what went wrong.'),
        ('Place your request', 'Still want a refund? Go to <b>My Billing &gt; Withdraw Funds</b> and follow the steps.'),
        ('Get your refund', 'We pay it back the same way you paid.'),
    ],
    'note_title': 'Before you withdraw',
    'note': ['The amount may change slightly because of exchange rates or payment gateway charges.',
             'We may put your account on hold if the refund takes your Total Receipts below the minimum activation amount.'],
}

FAQ = [
    ('Do I need to pay to create an account?', 'No. There is no activation or sign-up fee. To start selling, you make a first deposit, and you can use all of it to buy our products. <a href="/pricing">See pricing</a>.'),
    ('Why was less added to my balance than I paid?', 'For card and PayPal payments, the transaction fee is deducted before the funds reach your balance.'),
    ('Do my funds expire?', 'No. Your funds have no time limit, and you can use all of them to buy any of our products and services.'),
    ('What happens if my balance runs out?', 'You can add any amount whenever you need to. If a customer orders while your balance is too low, the order stays in Pending Execution until you add the funds.'),
    ('What are Total Receipts?', 'Total Receipts is all the business you have done with us, plus your current deposit. It decides your pricing slab, so your prices get better as it grows. <a href="/pricing">See pricing</a>.'),
    ('What name will I see on my statement?', 'It depends on how you pay. Look for the statement name listed with your <a href="#methods">payment method</a>.'),
    ('Who can I ask about payment or refund charges?', f'<a href="{HELP}">Sign in to our helpdesk</a> and raise a billing request.'),
]
CTA = {'eyebrow': 'Get started', 'title': 'Ready to start selling?', 'lead': 'Create your account, add funds when you are ready, and sell under your own brand.'}
LOGO_LINE = 'Pay with the methods you already use'
LOGOS = {'in': ['Visa', 'Mastercard', 'RuPay', 'American Express', 'Discover', 'PayU', 'CCAvenue', 'PayPal'],
         'gl': ['Visa', 'Mastercard', 'American Express', 'Discover', 'PayPal', 'WebMoney', 'Alipay', 'UMPay', 'Ebanx']}
