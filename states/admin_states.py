"""
states/admin_states.py — FSM for admin panel
"""
from aiogram.fsm.state import State, StatesGroup

class LoginState(StatesGroup):
    waiting_language = State()  # Initial language selection at start
    waiting_role = State()
    waiting_username = State()
    waiting_password = State()
    waiting_language_change = State()  # Language change from menu (when logged in)
    waiting_manager_select = State()  # Manager name selection from list


class CompleteOrderState(StatesGroup):
    waiting_photo = State()  # Waiting for completion photo

class AddEmployeeState(StatesGroup):
    waiting_name = State()       # Waiting for employee name
    waiting_confirm = State()    # Confirm before adding

class RenameEmployeeState(StatesGroup):
    waiting_select = State()  # Waiting for employee selection from list
    waiting_name = State()    # Waiting for new name

class DeleteEmployeeState(StatesGroup):
    waiting_select = State()  # Waiting for employee selection from list

class AttendanceState(StatesGroup):
    waiting_action = State()
    waiting_employee = State()
    waiting_edit_employee = State()
    waiting_edit_status = State()

class AddServiceState(StatesGroup):
    waiting_name = State()
    waiting_price = State()  # Reused for each car type (stored in FSM data)

class ManageServiceState(StatesGroup):
    waiting_select_for_delete = State()
    waiting_select_for_edit = State()
    waiting_choose_edit_type = State()
    waiting_new_name = State()
    waiting_price = State()  # Reused for each car type (stored in FSM data)

class AddCarTypeState(StatesGroup):
    waiting_name_ru = State()
    waiting_name_uz = State()
    waiting_icon = State()

class EditCarTypeState(StatesGroup):
    waiting_select = State()
    waiting_field = State()
    waiting_name_ru = State()
    waiting_name_uz = State()
    waiting_icon = State()

class DeleteCarTypeState(StatesGroup):
    waiting_select = State()
    waiting_confirm = State()

class CreateOrderState(StatesGroup):
    waiting_vehicle_type = State()
    selecting_services = State()
    waiting_client_name = State()   # optional
    waiting_car_number = State()    # optional
    selecting_employee = State()
    waiting_discount = State()      # discount selection


class ManageManagerState(StatesGroup):
    """For HEAD to manage managers (add, rename, change password)"""
    waiting_username = State()       # For adding new manager name
    waiting_password = State()       # For adding new manager
    waiting_manager_for_rename = State()
    waiting_manager_for_password = State()
    waiting_manager_for_delete = State()
    waiting_new_name = State()       # For renaming manager
    waiting_new_password = State()   # For changing manager password
    waiting_delete_confirm = State()


class ConfirmDeleteState(StatesGroup):
    """States for delete confirmation flows"""
    waiting_service_delete = State()


class EditOrderState(StatesGroup):
    """States for editing an active order (MANAGER only)"""
    waiting_order_select = State()       # Select order from list
    waiting_edit_action = State()        # Choose what to edit
    waiting_vehicle_type_edit = State()  # Change vehicle type
    selecting_services_edit = State()    # Change services
    selecting_employee_edit = State()    # Change employee
    waiting_car_number = State()         # Change car number
    waiting_client_name = State()        # Change client name


class TenantSwitchState(StatesGroup):
    """States for switching between multiple tenants"""
    waiting_tenant_switch = State()


class SaasAdminState(StatesGroup):
    waiting_tenant_name = State()
    waiting_tenant_slug = State()
    waiting_head_login = State()
    waiting_head_password = State()
    waiting_invite_slug = State()
    waiting_invite_ttl = State()
    waiting_switch_slug = State()
    waiting_confirm_disable = State()