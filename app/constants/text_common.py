from app.core.i18n import _


class ButtonsTexts:
    BACK_TO_ADMIN_PANEL = _("⬅️ Back to Admin Panel")
    BACK_TO_USER_PANEL = _("⬅️ Back to User Panel")
    YES = _("✅ Yes")
    NO = _("❌ No")

class Messages:
    ERROR_IN_PROCESSING = _("⚠️ An error occurred while processing your request. Please try again.")
    INVALID_COMMAND = _("❌ Invalid command entered. Please select a valid option from the panel.")
    USER_NOT_EXISTING_WITH_THIS_USER_ID = _("⚠️ No user found with ID <b>%(user_id)d</b>.")
    INVALID_USER_ID = _("⚠️ Invalid user ID.")
    INCREASED = _("increased")
    DECREASED = _("decreased")
    GIVE_ME_YOUR_MESSAGE = _("✉ Please send me the message you want to broadcast. You can also include media if you wish.")
    START_TEXT = _(
        "<b>👋 Welcome!</b>\n\n"
        "Glad to see you here! This is your <i>Main Dashboard</i> 🚀.\n"
        "From here, you can explore all the features, manage your settings, "
        "and start your journey with us. ✨\n\n"
        "Use the buttons below to navigate and get started!"
    )
    CHANGE_OPERATOR = _(
        "<b>📡 Choose SIM Operator</b>\n"
        "Select your 📶 network to continue.\n"
        "<b>👇 Continue</b>"
    )
    INVALID_VPN_ID = _("⚠️ No vpn found with ID <b>%(vpn_id)s</b>.")
    ARE_YOU_SURE = _("🙄 Are you sure ???")
