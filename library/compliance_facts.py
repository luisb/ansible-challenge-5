#!/usr/bin/python
from ansible.module_utils.basic import AnsibleModule

def main():
    module = AnsibleModule(argument_spec=dict())

    selinux_enabled = True if selinux_status == 'enabled' else False
    firewalld_running = True if firewalld_status == 'running' else False

    result = {
            "changed": False,
            "ansible_facts": {
                "compliance": {
                    "selinux_enabled": selinux_enabled,
                    "firewalld_running": firewalld_running
                    }
                }
            }
    module.exit_json(**result)


if __name__ == "__main__":
    main()
