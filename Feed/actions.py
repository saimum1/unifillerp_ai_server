# Feed/actions.py
from Feed.triggers import BUYER_TRIGGERS, NOC_PENDING_TRIGGERS, SUBCATEGORY_TRIGGERS

ACTION_MAP = {
    "get_buyer_list": BUYER_TRIGGERS,
    "get_noc_pending": NOC_PENDING_TRIGGERS,
    "get_subcategories": SUBCATEGORY_TRIGGERS
}