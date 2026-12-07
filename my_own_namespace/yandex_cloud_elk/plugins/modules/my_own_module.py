#!/usr/bin/python

# Copyright: (c) 2026, Your Name <your.email@example.org>
# GNU General Public License v3.0+ (see COPYING or https://gnu.org)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module

short_description: Create a text file with specified content

version_added: "1.0.0"

description:
    - This module creates a text file on the remote host at the path specified by the path parameter with the content specified by the content parameter.

options:
    path:
        description: Path to the file to be created on the remote host.
        required: true
        type: str
    content:
        description: Content to write into the text file.
        required: true
        type: str

author:
    - Alexey Gusev (@netolearning777)
'''

EXAMPLES = r'''
- name: Create a text file with content
  nmy_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/test_file.txt
    content: Hello, Ansible!
'''

RETURN = r'''
path:
    description: Path to the created or modified file.
    type: str
    returned: always
    sample: '/tmp/test_file.txt'
content:
    description: Content written to the file.
    type: str
    returned: always
    sample: 'Hello, Ansible!'
'''

import os
from ansible.module_utils.basic import AnsibleModule


def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )

    result = dict(
        changed=False,
        path='',
        content=''
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    file_path = module.params['path']
    file_content = module.params['content']

    result['path'] = file_path
    result['content'] = file_content

    # Проверяем, существует ли файл и совпадает ли его содержимое (идемпотентность)
    need_update = True
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                if f.read() == file_content:
                    need_update = False
        except Exception as e:
            module.fail_json(msg=f"Failed to read existing file {file_path}: {str(e)}", **result)

    if need_update:
        result['changed'] = True

    if module.check_mode:
        module.exit_json(**result)

    if need_update:
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(file_content)
        except Exception as e:
            module.fail_json(msg=f"Failed to write to file {file_path}: {str(e)}", **result)

    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()

