# Ansible Collection: my_own_namespace.yandex_cloud_elk

Коллекция содержит пользовательский модуль `my_own_module` и роль `create_file_role` для создания текстовых файлов с заданным содержимым на управляемых хостах.

## Состав коллекции

* **Модуль:** `my_own_namespace.yandex_cloud_elk.my_own_module` — создаёт или обновляет текстовый файл по указанному пути.
* **Роль:** `my_own_namespace.yandex_cloud_elk.create_file_role` — обёртка над модулем с параметрами по умолчанию.

## Требования

* Ansible >= 2.20
* Python >= 3.8

## Установка

Установка из локального архива:

```bash
ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
```

## Пример использования

```yaml
---
- name: Create text file using collection role
  hosts: localhost
  roles:
    - role: my_own_namespace.yandex_cloud_elk.create_file_role
      vars:
        file_path: /tmp/example.txt
        file_content: "Hello from collection!"
```

## Лицензия

GPL-3.0-or-later
