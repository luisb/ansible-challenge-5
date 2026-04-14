#!/usr/bin/python
from ansible.module_utils.basic import AnsibleModule

def main():
    module = AnsibleModule(argument_spec=())
    result = {
            "changed": False,
            "ansible_facts": {
                "compliance": {
                    "selinux_expected": True,
                    "firewalld_expected": True
                    }
                }
            }
    module.exit_json(**result)


if __name__ == "__main__":
    main()
