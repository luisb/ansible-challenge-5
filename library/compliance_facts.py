#!/usr/bin/python
from ansible.module_utils.basic import AnsibleModule

def main():
    module = AnsibleModule(argument_spec=dict(
        selinux_status=dict(type='str', required=True),
        firewalld_status=dict(type='str', required=True),
        ),
        supports_check_mode=True,
    )
    
    selinux_status = module.params['selinux_status']
    firewalld_status = module.params['firewalld_status']

    selinux_enabled = True if selinux_status == 'enabled' else False
    firewalld_running = True if firewalld_status == 'running' else False

    result = {
            "changed": False,
            "ansible_facts": {
                "compliance": {
                    "selinux_enabled": selinux_enabled,
                    "firewalld_running": firewalld_running,
                    "needs_hardening": not (selinux_enabled and firewalld_running)
                    }
                }
            }
    module.exit_json(**result)


if __name__ == "__main__":
    main()
