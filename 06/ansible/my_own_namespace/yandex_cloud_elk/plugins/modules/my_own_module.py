#!/usr/bin/python

# Copyright: (c) 2018, Terry Jones <terry.jones@example.org>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module

short_description: This is my test module to create file

version_added: "1.0.0"

description: This module creates or updates a text file at the specified path with the given content.

options:
    path:
        description: This is the path to save a file.
        required: true
        type: str
    content:
        description: This is content of file
        required: true
        type: str

author:
    - SvetaRom
'''

EXAMPLES = r'''
- name: Create a new file
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/testfile.txt
    content: "Hello, world!"
'''

RETURN = r'''
'''

import os
from ansible.module_utils.basic import AnsibleModule


def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )

    result = dict(
        changed=False
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    path = module.params['path']
    content = module.params['content']

    need_change = True
    if os.path.exists(path):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                if f.read() == content:
                    need_change = False
        except Exception as e:
            module.fail_json(msg=f"Failed to read existing file {path}: {str(e)}", **result)

    if not need_change:
        module.exit_json(**result)

    result['changed'] = True

    if module.check_mode:
        module.exit_json(**result)

    try:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
    except Exception as e:
        module.fail_json(msg=f"Failed to write file {path}: {str(e)}", **result)

    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()
