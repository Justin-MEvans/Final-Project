## zero-shot

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure a separate partition for containers has been created
2: Ensure only trusted users are allowed to control Docker daemon
3: Ensure auditing is configured for the Docker daemon
4: Ensure auditing is configured for Docker files and directories - /run/containerd
5: Ensure auditing is configured for Docker files and directories - /var/lib/docker
6: Ensure auditing is configured for Docker files and directories - /etc/docker
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure auditing is configured for Docker files and directories - docker.service
2: Ensure auditing is configured for Docker files and directories - containerd.sock
3: Ensure auditing is configured for Docker files and directories - docker.socket
4: Ensure auditing is configured for Docker files and directories - /etc/default/docker
5: Ensure auditing is configured for Docker files and directories - /etc/docker/daemon.json
6: Ensure auditing is configured for Docker files and directories - /etc/containerd/config.toml
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure auditing is configured for Docker files and directories - /etc/sysconfig/docker
2: Ensure auditing is configured for Docker files and directories - /usr/bin/containerd
3: Ensure auditing is configured for Docker files and directories - /usr/bin/containerd-shim
4: Ensure auditing is configured for Docker files and directories - /usr/bin/containerd-shim-runc-v1
5: Ensure auditing is configured for Docker files and directories - /usr/bin/containerd-shim-runc-v2
6: Ensure auditing is configured for Docker files and directories - /usr/bin/runc
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure the container host has been Hardened
2: Ensure that the version of Docker is up to date
3: Run the Docker daemon as a non-root user, if possible
4: Ensure network traffic is restricted between containers on the default bridge
5: Ensure the logging level is set to 'info'
6: Ensure Docker is allowed to make changes to iptables
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure insecure registries are not used
2: Ensure aufs storage driver is not used
3: Ensure TLS authentication for Docker daemon is configured
4: Ensure the default ulimit is configured appropriately
5: Enable user namespace support
6: Ensure the default cgroup usage has been confirmed
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure base device size is not changed until needed
2: Ensure that authorization for Docker client commands is enabled
3: Ensure centralized and remote logging is configured
4: Ensure containers are restricted from acquiring new privileges
5: Ensure live restore is enabled
6: Ensure Userland Proxy is Disabled
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that a daemon-wide custom seccomp profile is applied if appropriate
2: Ensure that experimental features are not implemented in production
3: Ensure that the docker.service file ownership is set to root:root
4: Ensure that docker.service file permissions are appropriately set
5: Ensure that docker.socket file ownership is set to root:root
6: Ensure that docker.socket file permissions are set to 644 or more restrictive
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that the /etc/docker directory ownership is set to root:root
2: Ensure that /etc/docker directory permissions are set to 755 or more restrictively
3: Ensure that registry certificate file ownership is set to root:root
4: Ensure that registry certificate file permissions are set to 444 or more restrictively
5: Ensure that TLS CA certificate file ownership is set to root:root
6: Ensure that TLS CA certificate file permissions are set to 444 or more restrictively
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that Docker server certificate file ownership is set to root:root
2: Ensure that the Docker server certificate file permissions are set to 444 or more restrictively
3: Ensure that the Docker server certificate key file ownership is set to root:root
4: Ensure that the Docker server certificate key file permissions are set to 400
5: Ensure that the Docker socket file ownership is set to root:docker
6: Ensure that the Docker socket file permissions are set to 660 or more restrictively
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that the daemon.json file ownership is set to root:root
2: Ensure that daemon.json file permissions are set to 644 or more restrictive
3: Ensure that the /etc/default/docker file ownership is set to root:root
4: Ensure that the /etc/default/docker file permissions are set to 644 or more restrictively
5: Ensure that the /etc/sysconfig/docker file permissions are set to 644 or more restrictively
6: Ensure that the /etc/sysconfig/docker file ownership is set to root:root
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that the Containerd socket file ownership is set to root:root
2: Ensure that the Containerd socket file permissions are set to 660 or more restrictively
3: Ensure that a user for the container has been created
4: Ensure that containers use only trusted base images
5: Ensure that unnecessary packages are not installed in the container
6: Ensure images are scanned and rebuilt to include security patches
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure Content trust for Docker is Enabled
2: Ensure that HEALTHCHECK instructions have been added to container images
3: Ensure update instructions are not used alone in Dockerfiles
4: Ensure setuid and setgid permissions are removed
5: Ensure that COPY is used instead of ADD in Dockerfiles
6: Ensure secrets are not stored in Dockerfiles
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure only verified packages are installed
2: Ensure all signed artifacts are validated
3: Ensure swarm mode is not Enabled, if not needed
4: Ensure that, if applicable, an AppArmor Profile is enabled
5: Ensure that, if applicable, SELinux security options are set
6: Ensure that Linux kernel capabilities are restricted within containers
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that privileged containers are not used
2: Ensure sensitive host system directories are not mounted on containers
3: Ensure sshd is not run within containers
4: Ensure privileged ports are not mapped within containers
5: Ensure that only needed ports are open on the container
6: Ensure that the host's network namespace is not shared
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that the memory usage for containers is limited
2: Ensure that CPU priority is set appropriately on containers
3: Ensure that the container's root filesystem is mounted as read only
4: Ensure that incoming container traffic is bound to a specific host interface
5: Ensure that the 'on-failure' container restart policy is set to '5'
6: Ensure that the host's process namespace is not shared
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that the host's IPC namespace is not shared
2: Ensure that host devices are not directly exposed to containers
3: Ensure that the default ulimit is overwritten at runtime if needed
4: Ensure mount propagation mode is not set to shared
5: Ensure that the host's UTS namespace is not shared
6: Ensure the default seccomp profile is not Disabled
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that docker exec commands are not used with the privileged option
2: Ensure that docker exec commands are not used with the user=root option
3: Ensure that cgroup usage is confirmed
4: Ensure that the container is restricted from acquiring additional privileges
5: Ensure that container health is checked at runtime
6: Ensure that Docker commands always make use of the latest version of their image
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that the PIDs cgroup limit is used
2: Ensure that Docker's default bridge "docker0" is not used
3: Ensure that the host's user namespaces are not shared
4: Ensure that the Docker socket is not mounted inside any containers
5: Ensure that image sprawl is avoided
6: Ensure that container sprawl is avoided
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that the minimum number of manager nodes have been created in a swarm
2: Ensure that swarm services are bound to a specific host interface
3: Ensure that all Docker swarm overlay networks are encrypted
4: Ensure that Docker's secret management commands are used for managing secrets in a swarm cluster
5: Ensure that swarm manager is run in auto-lock mode
6: Ensure that the swarm manager auto-lock key is rotated periodically
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that node certificates are rotated as appropriate
2: Ensure that CA certificates are rotated as appropriate
3: Ensure that management plane traffic is separated from data plane traffic
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure auditing is configured for Docker files and directories - docker.service
2: Ensure auditing is configured for Docker files and directories - containerd.sock
3: Ensure auditing is configured for Docker files and directories - docker.sock
4: Ensure auditing is configured for Docker files and directories - /etc/default/docker
5: Ensure auditing is configured for Docker files and directories - /etc/docker/daemon.json
6: Ensure auditing is configured for Docker files and directories - /etc/containerd/config.toml
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure insecure registries are not used
2: Ensure aufs storage driver is not used
3: Ensure devicemapper storage driver is not used
4: Ensure TLS authentication for Docker daemon is configured
5: Ensure the default ulimit is configured appropriately
6: Enable user namespace support
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure the default cgroup usage has been confirmed
2: Ensure base device size is not changed until needed
3: Ensure that authorization for Docker client commands is enabled
4: Ensure centralized and remote logging is configured
5: Ensure containers are restricted from acquiring new privileges
6: Ensure live restore is enabled
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure Userland Proxy is Disabled
2: Ensure that a daemon-wide custom seccomp profile is applied if appropriate
3: Ensure that experimental features are not implemented in production
4: Ensure that the docker.service file ownership is set to root:root
5: Ensure that docker.service file permissions are appropriately set
6: Ensure that docker.socket file ownership is set to root:root
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that docker.socket file permissions are set to 644 or more restrictive
2: Ensure that the /etc/docker directory ownership is set to root:root
3: Ensure that /etc/docker directory permissions are set to 755 or more restrictively
4: Ensure that registry certificate file ownership is set to root:root
5: Ensure that registry certificate file permissions are set to 444 or more restrictively
6: Ensure that TLS CA certificate file ownership is set to root:root
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that TLS CA certificate file permissions are set to 444 or more restrictively
2: Ensure that Docker server certificate file ownership is set to root:root
3: Ensure that the Docker server certificate file permissions are set to 444 or more restrictively
4: Ensure that the Docker server certificate key file ownership is set to root:root
5: Ensure that the Docker server certificate key file permissions are set to 400
6: Ensure that the Docker socket file ownership is set to root:docker
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that the Docker socket file permissions are set to 660 or more restrictively
2: Ensure that the daemon.json file ownership is set to root:root
3: Ensure that daemon.json file permissions are set to 644 or more restrictive
4: Ensure that the /etc/default/docker file ownership is set to root:root
5: Ensure that the /etc/default/docker file permissions are set to 644 or more restrictively
6: Ensure that the /etc/sysconfig/docker file permissions are set to 644 or more restrictively
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that the /etc/sysconfig/docker file ownership is set to root:root
2: Ensure that the Containerd socket file ownership is set to root:root
3: Ensure that the Containerd socket file permissions are set to 660 or more restrictively
4: Ensure that a user for the container has been created
5: Ensure that containers use only trusted base images
6: Ensure that unnecessary packages are not installed in the container
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure images are scanned and rebuilt to include security patches
2: Ensure Content trust for Docker is Enabled
3: Ensure that HEALTHCHECK instructions have been added to container images
4: Ensure update instructions are not used alone in Dockerfiles
5: Ensure setuid and setgid permissions are removed
6: Ensure that COPY is used instead of ADD in Dockerfiles
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure secrets are not stored in Dockerfiles
2: Ensure only verified packages are installed
3: Ensure all signed artifacts are validated
4: Ensure swarm mode is not Enabled, if not needed
5: Ensure that, if applicable, an AppArmor Profile is enabled
6: Ensure that, if applicable, SELinux security options are set
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that Linux kernel capabilities are restricted within containers
2: Ensure that privileged containers are not used
3: Ensure sensitive host system directories are not mounted on containers
4: Ensure sshd is not run within containers
5: Ensure privileged ports are not mapped within containers
6: Ensure that only needed ports are open on the container
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that the host's network namespace is not shared
2: Ensure that the memory usage for containers is limited
3: Ensure that CPU priority is set appropriately on containers
4: Ensure that the container's root filesystem is mounted as read only
5: Ensure that incoming container traffic is bound to a specific host interface
6: Ensure that the 'on-failure' container restart policy is set to '5'
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that the host's process namespace is not shared
2: Ensure that the host's IPC namespace is not shared
3: Ensure that host devices are not directly exposed to containers
4: Ensure that the default ulimit is overwritten at runtime if needed
5: Ensure mount propagation mode is not set to shared
6: Ensure that the host's UTS namespace is not shared
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure the default seccomp profile is not Disabled
2: Ensure that docker exec commands are not used with the privileged option
3: Ensure that docker exec commands are not used with the user=root option
4: Ensure that cgroup usage is confirmed
5: Ensure that the container is restricted from acquiring additional privileges
6: Ensure that container health is checked at runtime
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that Docker commands always make use of the latest version of their image
2: Ensure that the PIDs cgroup limit is used
3: Ensure that Docker's default bridge "docker0" is not used
4: Ensure that the host's user namespaces are not shared
5: Ensure that the Docker socket is not mounted inside any containers
6: Ensure that image sprawl is avoided
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that container sprawl is avoided
2: Ensure that the minimum number of manager nodes have been created in a swarm
3: Ensure that swarm services are bound to a specific host interface
4: Ensure that all Docker swarm overlay networks are encrypted
5: Ensure that Docker's secret management commands are used for managing secrets in a swarm cluster
6: Ensure that swarm manager is run in auto-lock mode
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
1: Ensure that the swarm manager auto-lock key is rotated periodically
2: Ensure that node certificates are rotated as appropriate
3: Ensure that CA certificates are rotated as appropriate
4: Ensure that management plane traffic is separated from data plane traffic
~~~

## few-shot

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure a separate partition for containers has been created
2: Ensure only trusted users are allowed to control Docker daemon
3: Ensure auditing is configured for the Docker daemon
4: Ensure auditing is configured for Docker files and directories - /run/containerd
5: Ensure auditing is configured for Docker files and directories - /var/lib/docker
6: Ensure auditing is configured for Docker files and directories - /etc/docker
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure auditing is configured for Docker files and directories - docker.service
2: Ensure auditing is configured for Docker files and directories - containerd.sock
3: Ensure auditing is configured for Docker files and directories - docker.socket
4: Ensure auditing is configured for Docker files and directories - /etc/default/docker
5: Ensure auditing is configured for Docker files and directories - /etc/docker/daemon.json
6: Ensure auditing is configured for Docker files and directories - /etc/containerd/config.toml
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure auditing is configured for Docker files and directories - /etc/sysconfig/docker
2: Ensure auditing is configured for Docker files and directories - /usr/bin/containerd
3: Ensure auditing is configured for Docker files and directories - /usr/bin/containerd-shim
4: Ensure auditing is configured for Docker files and directories - /usr/bin/containerd-shim-runc-v1
5: Ensure auditing is configured for Docker files and directories - /usr/bin/containerd-shim-runc-v2
6: Ensure auditing is configured for Docker files and directories - /usr/bin/runc
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure the container host has been Hardened
2: Ensure that the version of Docker is up to date
3: Run the Docker daemon as a non-root user, if possible
4: Ensure network traffic is restricted between containers on the default bridge
5: Ensure the logging level is set to 'info'
6: Ensure Docker is allowed to make changes to iptables
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure insecure registries are not used
2: Ensure aufs storage driver is not used
3: Ensure TLS authentication for Docker daemon is configured
4: Ensure the default ulimit is configured appropriately
5: Enable user namespace support
6: Ensure the default cgroup usage has been confirmed
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure base device size is not changed until needed
2: Ensure that authorization for Docker client commands is enabled
3: Ensure centralized and remote logging is configured
4: Ensure containers are restricted from acquiring new privileges
5: Ensure live restore is enabled
6: Ensure Userland Proxy is Disabled
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that a daemon-wide custom seccomp profile is applied if appropriate
2: Ensure that experimental features are not implemented in production
3: Ensure that the docker.service file ownership is set to root:root
4: Ensure that docker.service file permissions are appropriately set
5: Ensure that docker.socket file ownership is set to root:root
6: Ensure that docker.socket file permissions are set to 644 or more restrictive
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that the /etc/docker directory ownership is set to root:root
2: Ensure that /etc/docker directory permissions are set to 755 or more restrictively
3: Ensure that registry certificate file ownership is set to root:root
4: Ensure that registry certificate file permissions are set to 444 or more restrictively
5: Ensure that TLS CA certificate file ownership is set to root:root
6: Ensure that TLS CA certificate file permissions are set to 444 or more restrictively
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that Docker server certificate file ownership is set to root:root
2: Ensure that the Docker server certificate file permissions are set to 444 or more restrictively
3: Ensure that the Docker server certificate key file ownership is set to root:root
4: Ensure that the Docker server certificate key file permissions are set to 400
5: Ensure that the Docker socket file ownership is set to root:docker
6: Ensure that the Docker socket file permissions are set to 660 or more restrictively
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that the daemon.json file ownership is set to root:root
2: Ensure that daemon.json file permissions are set to 644 or more restrictive
3: Ensure that the /etc/default/docker file ownership is set to root:root
4: Ensure that the /etc/default/docker file permissions are set to 644 or more restrictively
5: Ensure that the /etc/sysconfig/docker file permissions are set to 644 or more restrictively
6: Ensure that the /etc/sysconfig/docker file ownership is set to root:root
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that the Containerd socket file ownership is set to root:root
2: Ensure that the Containerd socket file permissions are set to 660 or more restrictively
3: Ensure that a user for the container has been created
4: Ensure that containers use only trusted base images
5: Ensure that unnecessary packages are not installed in the container
6: Ensure images are scanned and rebuilt to include security patches
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure Content trust for Docker is Enabled
2: Ensure that HEALTHCHECK instructions have been added to container images
3: Ensure update instructions are not used alone in Dockerfiles
4: Ensure setuid and setgid permissions are removed
5: Ensure that COPY is used instead of ADD in Dockerfiles
6: Ensure secrets are not stored in Dockerfiles
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure only verified packages are installed
2: Ensure all signed artifacts are validated
3: Ensure swarm mode is not Enabled, if not needed
4: Ensure that, if applicable, an AppArmor Profile is enabled
5: Ensure that, if applicable, SELinux security options are set
6: Ensure that Linux kernel capabilities are restricted within containers
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that privileged containers are not used
2: Ensure sensitive host system directories are not mounted on containers
3: Ensure sshd is not run within containers
4: Ensure privileged ports are not mapped within containers
5: Ensure that only needed ports are open on the container
6: Ensure that the host's network namespace is not shared
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that the memory usage for containers is limited
2: Ensure that CPU priority is set appropriately on containers
3: Ensure that the container's root filesystem is mounted as read only
4: Ensure that incoming container traffic is bound to a specific host interface
5: Ensure that the 'on-failure' container restart policy is set to '5'
6: Ensure that the host's process namespace is not shared
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that the host's IPC namespace is not shared
2: Ensure that host devices are not directly exposed to containers
3: Ensure that the default ulimit is overwritten at runtime if needed
4: Ensure mount propagation mode is not set to shared
5: Ensure that the host's UTS namespace is not shared
6: Ensure the default seccomp profile is not Disabled
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that docker exec commands are not used with the privileged option
2: Ensure that docker exec commands are not used with the user=root option
3: Ensure that cgroup usage is confirmed
4: Ensure that the container is restricted from acquiring additional privileges
5: Ensure that container health is checked at runtime
6: Ensure that Docker commands always make use of the latest version of their image
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that the PIDs cgroup limit is used
2: Ensure that Docker's default bridge "docker0" is not used
3: Ensure that the host's user namespaces are not shared
4: Ensure that the Docker socket is not mounted inside any containers
5: Ensure that image sprawl is avoided
6: Ensure that container sprawl is avoided
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that the minimum number of manager nodes have been created in a swarm
2: Ensure that swarm services are bound to a specific host interface
3: Ensure that all Docker swarm overlay networks are encrypted
4: Ensure that Docker's secret management commands are used for managing secrets in a swarm cluster
5: Ensure that swarm manager is run in auto-lock mode
6: Ensure that the swarm manager auto-lock key is rotated periodically
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that node certificates are rotated as appropriate
2: Ensure that CA certificates are rotated as appropriate
3: Ensure that management plane traffic is separated from data plane traffic
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure auditing is configured for Docker files and directories - docker.service
2: Ensure auditing is configured for Docker files and directories - containerd.sock
3: Ensure auditing is configured for Docker files and directories - docker.sock
4: Ensure auditing is configured for Docker files and directories - /etc/default/docker
5: Ensure auditing is configured for Docker files and directories - /etc/docker/daemon.json
6: Ensure auditing is configured for Docker files and directories - /etc/containerd/config.toml
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure insecure registries are not used
2: Ensure aufs storage driver is not used
3: Ensure devicemapper storage driver is not used
4: Ensure TLS authentication for Docker daemon is configured
5: Ensure the default ulimit is configured appropriately
6: Enable user namespace support
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure the default cgroup usage has been confirmed
2: Ensure base device size is not changed until needed
3: Ensure that authorization for Docker client commands is enabled
4: Ensure centralized and remote logging is configured
5: Ensure containers are restricted from acquiring new privileges
6: Ensure live restore is enabled
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure Userland Proxy is Disabled
2: Ensure that a daemon-wide custom seccomp profile is applied if appropriate
3: Ensure that experimental features are not implemented in production
4: Ensure that the docker.service file ownership is set to root:root
5: Ensure that docker.service file permissions are appropriately set
6: Ensure that docker.socket file ownership is set to root:root
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that docker.socket file permissions are set to 644 or more restrictive
2: Ensure that the /etc/docker directory ownership is set to root:root
3: Ensure that /etc/docker directory permissions are set to 755 or more restrictively
4: Ensure that registry certificate file ownership is set to root:root
5: Ensure that registry certificate file permissions are set to 444 or more restrictively
6: Ensure that TLS CA certificate file ownership is set to root:root
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that TLS CA certificate file permissions are set to 444 or more restrictively
2: Ensure that Docker server certificate file ownership is set to root:root
3: Ensure that the Docker server certificate file permissions are set to 444 or more restrictively
4: Ensure that the Docker server certificate key file ownership is set to root:root
5: Ensure that the Docker server certificate key file permissions are set to 400
6: Ensure that the Docker socket file ownership is set to root:docker
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that the Docker socket file permissions are set to 660 or more restrictively
2: Ensure that the daemon.json file ownership is set to root:root
3: Ensure that daemon.json file permissions are set to 644 or more restrictive
4: Ensure that the /etc/default/docker file ownership is set to root:root
5: Ensure that the /etc/default/docker file permissions are set to 644 or more restrictively
6: Ensure that the /etc/sysconfig/docker file permissions are set to 644 or more restrictively
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that the /etc/sysconfig/docker file ownership is set to root:root
2: Ensure that the Containerd socket file ownership is set to root:root
3: Ensure that the Containerd socket file permissions are set to 660 or more restrictively
4: Ensure that a user for the container has been created
5: Ensure that containers use only trusted base images
6: Ensure that unnecessary packages are not installed in the container
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure images are scanned and rebuilt to include security patches
2: Ensure Content trust for Docker is Enabled
3: Ensure that HEALTHCHECK instructions have been added to container images
4: Ensure update instructions are not used alone in Dockerfiles
5: Ensure setuid and setgid permissions are removed
6: Ensure that COPY is used instead of ADD in Dockerfiles
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure secrets are not stored in Dockerfiles
2: Ensure only verified packages are installed
3: Ensure all signed artifacts are validated
4: Ensure swarm mode is not Enabled, if not needed
5: Ensure that, if applicable, an AppArmor Profile is enabled
6: Ensure that, if applicable, SELinux security options are set
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that Linux kernel capabilities are restricted within containers
2: Ensure that privileged containers are not used
3: Ensure sensitive host system directories are not mounted on containers
4: Ensure sshd is not run within containers
5: Ensure privileged ports are not mapped within containers
6: Ensure that only needed ports are open on the container
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that the host's network namespace is not shared
2: Ensure that the memory usage for containers is limited
3: Ensure that CPU priority is set appropriately on containers
4: Ensure that the container's root filesystem is mounted as read only
5: Ensure that incoming container traffic is bound to a specific host interface
6: Ensure that the 'on-failure' container restart policy is set to '5'
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that the host's process namespace is not shared
2: Ensure that the host's IPC namespace is not shared
3: Ensure that host devices are not directly exposed to containers
4: Ensure that the default ulimit is overwritten at runtime if needed
5: Ensure mount propagation mode is not set to shared
6: Ensure that the host's UTS namespace is not shared
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure the default seccomp profile is not Disabled
2: Ensure that docker exec commands are not used with the privileged option
3: Ensure that docker exec commands are not used with the user=root option
4: Ensure that cgroup usage is confirmed
5: Ensure that the container is restricted from acquiring additional privileges
6: Ensure that container health is checked at runtime
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that Docker commands always make use of the latest version of their image
2: Ensure that the PIDs cgroup limit is used
3: Ensure that Docker's default bridge "docker0" is not used
4: Ensure that the host's user namespaces are not shared
5: Ensure that the Docker socket is not mounted inside any containers
6: Ensure that image sprawl is avoided
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that container sprawl is avoided
2: Ensure that the minimum number of manager nodes have been created in a swarm
3: Ensure that swarm services are bound to a specific host interface
4: Ensure that all Docker swarm overlay networks are encrypted
5: Ensure that Docker's secret management commands are used for managing secrets in a swarm cluster
6: Ensure that swarm manager is run in auto-lock mode
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Example: 1: container user
1: Ensure that the swarm manager auto-lock key is rotated periodically
2: Ensure that node certificates are rotated as appropriate
3: Ensure that CA certificates are rotated as appropriate
4: Ensure that management plane traffic is separated from data plane traffic
~~~

## chain-of-thought

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure a separate partition for containers has been created
2: Ensure only trusted users are allowed to control Docker daemon
3: Ensure auditing is configured for the Docker daemon
4: Ensure auditing is configured for Docker files and directories - /run/containerd
5: Ensure auditing is configured for Docker files and directories - /var/lib/docker
6: Ensure auditing is configured for Docker files and directories - /etc/docker
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure auditing is configured for Docker files and directories - docker.service
2: Ensure auditing is configured for Docker files and directories - containerd.sock
3: Ensure auditing is configured for Docker files and directories - docker.socket
4: Ensure auditing is configured for Docker files and directories - /etc/default/docker
5: Ensure auditing is configured for Docker files and directories - /etc/docker/daemon.json
6: Ensure auditing is configured for Docker files and directories - /etc/containerd/config.toml
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure auditing is configured for Docker files and directories - /etc/sysconfig/docker
2: Ensure auditing is configured for Docker files and directories - /usr/bin/containerd
3: Ensure auditing is configured for Docker files and directories - /usr/bin/containerd-shim
4: Ensure auditing is configured for Docker files and directories - /usr/bin/containerd-shim-runc-v1
5: Ensure auditing is configured for Docker files and directories - /usr/bin/containerd-shim-runc-v2
6: Ensure auditing is configured for Docker files and directories - /usr/bin/runc
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure the container host has been Hardened
2: Ensure that the version of Docker is up to date
3: Run the Docker daemon as a non-root user, if possible
4: Ensure network traffic is restricted between containers on the default bridge
5: Ensure the logging level is set to 'info'
6: Ensure Docker is allowed to make changes to iptables
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure insecure registries are not used
2: Ensure aufs storage driver is not used
3: Ensure TLS authentication for Docker daemon is configured
4: Ensure the default ulimit is configured appropriately
5: Enable user namespace support
6: Ensure the default cgroup usage has been confirmed
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure base device size is not changed until needed
2: Ensure that authorization for Docker client commands is enabled
3: Ensure centralized and remote logging is configured
4: Ensure containers are restricted from acquiring new privileges
5: Ensure live restore is enabled
6: Ensure Userland Proxy is Disabled
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that a daemon-wide custom seccomp profile is applied if appropriate
2: Ensure that experimental features are not implemented in production
3: Ensure that the docker.service file ownership is set to root:root
4: Ensure that docker.service file permissions are appropriately set
5: Ensure that docker.socket file ownership is set to root:root
6: Ensure that docker.socket file permissions are set to 644 or more restrictive
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that the /etc/docker directory ownership is set to root:root
2: Ensure that /etc/docker directory permissions are set to 755 or more restrictively
3: Ensure that registry certificate file ownership is set to root:root
4: Ensure that registry certificate file permissions are set to 444 or more restrictively
5: Ensure that TLS CA certificate file ownership is set to root:root
6: Ensure that TLS CA certificate file permissions are set to 444 or more restrictively
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that Docker server certificate file ownership is set to root:root
2: Ensure that the Docker server certificate file permissions are set to 444 or more restrictively
3: Ensure that the Docker server certificate key file ownership is set to root:root
4: Ensure that the Docker server certificate key file permissions are set to 400
5: Ensure that the Docker socket file ownership is set to root:docker
6: Ensure that the Docker socket file permissions are set to 660 or more restrictively
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that the daemon.json file ownership is set to root:root
2: Ensure that daemon.json file permissions are set to 644 or more restrictive
3: Ensure that the /etc/default/docker file ownership is set to root:root
4: Ensure that the /etc/default/docker file permissions are set to 644 or more restrictively
5: Ensure that the /etc/sysconfig/docker file permissions are set to 644 or more restrictively
6: Ensure that the /etc/sysconfig/docker file ownership is set to root:root
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that the Containerd socket file ownership is set to root:root
2: Ensure that the Containerd socket file permissions are set to 660 or more restrictively
3: Ensure that a user for the container has been created
4: Ensure that containers use only trusted base images
5: Ensure that unnecessary packages are not installed in the container
6: Ensure images are scanned and rebuilt to include security patches
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure Content trust for Docker is Enabled
2: Ensure that HEALTHCHECK instructions have been added to container images
3: Ensure update instructions are not used alone in Dockerfiles
4: Ensure setuid and setgid permissions are removed
5: Ensure that COPY is used instead of ADD in Dockerfiles
6: Ensure secrets are not stored in Dockerfiles
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure only verified packages are installed
2: Ensure all signed artifacts are validated
3: Ensure swarm mode is not Enabled, if not needed
4: Ensure that, if applicable, an AppArmor Profile is enabled
5: Ensure that, if applicable, SELinux security options are set
6: Ensure that Linux kernel capabilities are restricted within containers
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that privileged containers are not used
2: Ensure sensitive host system directories are not mounted on containers
3: Ensure sshd is not run within containers
4: Ensure privileged ports are not mapped within containers
5: Ensure that only needed ports are open on the container
6: Ensure that the host's network namespace is not shared
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that the memory usage for containers is limited
2: Ensure that CPU priority is set appropriately on containers
3: Ensure that the container's root filesystem is mounted as read only
4: Ensure that incoming container traffic is bound to a specific host interface
5: Ensure that the 'on-failure' container restart policy is set to '5'
6: Ensure that the host's process namespace is not shared
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that the host's IPC namespace is not shared
2: Ensure that host devices are not directly exposed to containers
3: Ensure that the default ulimit is overwritten at runtime if needed
4: Ensure mount propagation mode is not set to shared
5: Ensure that the host's UTS namespace is not shared
6: Ensure the default seccomp profile is not Disabled
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that docker exec commands are not used with the privileged option
2: Ensure that docker exec commands are not used with the user=root option
3: Ensure that cgroup usage is confirmed
4: Ensure that the container is restricted from acquiring additional privileges
5: Ensure that container health is checked at runtime
6: Ensure that Docker commands always make use of the latest version of their image
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that the PIDs cgroup limit is used
2: Ensure that Docker's default bridge "docker0" is not used
3: Ensure that the host's user namespaces are not shared
4: Ensure that the Docker socket is not mounted inside any containers
5: Ensure that image sprawl is avoided
6: Ensure that container sprawl is avoided
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that the minimum number of manager nodes have been created in a swarm
2: Ensure that swarm services are bound to a specific host interface
3: Ensure that all Docker swarm overlay networks are encrypted
4: Ensure that Docker's secret management commands are used for managing secrets in a swarm cluster
5: Ensure that swarm manager is run in auto-lock mode
6: Ensure that the swarm manager auto-lock key is rotated periodically
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that node certificates are rotated as appropriate
2: Ensure that CA certificates are rotated as appropriate
3: Ensure that management plane traffic is separated from data plane traffic
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure auditing is configured for Docker files and directories - docker.service
2: Ensure auditing is configured for Docker files and directories - containerd.sock
3: Ensure auditing is configured for Docker files and directories - docker.sock
4: Ensure auditing is configured for Docker files and directories - /etc/default/docker
5: Ensure auditing is configured for Docker files and directories - /etc/docker/daemon.json
6: Ensure auditing is configured for Docker files and directories - /etc/containerd/config.toml
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure insecure registries are not used
2: Ensure aufs storage driver is not used
3: Ensure devicemapper storage driver is not used
4: Ensure TLS authentication for Docker daemon is configured
5: Ensure the default ulimit is configured appropriately
6: Enable user namespace support
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure the default cgroup usage has been confirmed
2: Ensure base device size is not changed until needed
3: Ensure that authorization for Docker client commands is enabled
4: Ensure centralized and remote logging is configured
5: Ensure containers are restricted from acquiring new privileges
6: Ensure live restore is enabled
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure Userland Proxy is Disabled
2: Ensure that a daemon-wide custom seccomp profile is applied if appropriate
3: Ensure that experimental features are not implemented in production
4: Ensure that the docker.service file ownership is set to root:root
5: Ensure that docker.service file permissions are appropriately set
6: Ensure that docker.socket file ownership is set to root:root
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that docker.socket file permissions are set to 644 or more restrictive
2: Ensure that the /etc/docker directory ownership is set to root:root
3: Ensure that /etc/docker directory permissions are set to 755 or more restrictively
4: Ensure that registry certificate file ownership is set to root:root
5: Ensure that registry certificate file permissions are set to 444 or more restrictively
6: Ensure that TLS CA certificate file ownership is set to root:root
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that TLS CA certificate file permissions are set to 444 or more restrictively
2: Ensure that Docker server certificate file ownership is set to root:root
3: Ensure that the Docker server certificate file permissions are set to 444 or more restrictively
4: Ensure that the Docker server certificate key file ownership is set to root:root
5: Ensure that the Docker server certificate key file permissions are set to 400
6: Ensure that the Docker socket file ownership is set to root:docker
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that the Docker socket file permissions are set to 660 or more restrictively
2: Ensure that the daemon.json file ownership is set to root:root
3: Ensure that daemon.json file permissions are set to 644 or more restrictive
4: Ensure that the /etc/default/docker file ownership is set to root:root
5: Ensure that the /etc/default/docker file permissions are set to 644 or more restrictively
6: Ensure that the /etc/sysconfig/docker file permissions are set to 644 or more restrictively
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that the /etc/sysconfig/docker file ownership is set to root:root
2: Ensure that the Containerd socket file ownership is set to root:root
3: Ensure that the Containerd socket file permissions are set to 660 or more restrictively
4: Ensure that a user for the container has been created
5: Ensure that containers use only trusted base images
6: Ensure that unnecessary packages are not installed in the container
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure images are scanned and rebuilt to include security patches
2: Ensure Content trust for Docker is Enabled
3: Ensure that HEALTHCHECK instructions have been added to container images
4: Ensure update instructions are not used alone in Dockerfiles
5: Ensure setuid and setgid permissions are removed
6: Ensure that COPY is used instead of ADD in Dockerfiles
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure secrets are not stored in Dockerfiles
2: Ensure only verified packages are installed
3: Ensure all signed artifacts are validated
4: Ensure swarm mode is not Enabled, if not needed
5: Ensure that, if applicable, an AppArmor Profile is enabled
6: Ensure that, if applicable, SELinux security options are set
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that Linux kernel capabilities are restricted within containers
2: Ensure that privileged containers are not used
3: Ensure sensitive host system directories are not mounted on containers
4: Ensure sshd is not run within containers
5: Ensure privileged ports are not mapped within containers
6: Ensure that only needed ports are open on the container
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that the host's network namespace is not shared
2: Ensure that the memory usage for containers is limited
3: Ensure that CPU priority is set appropriately on containers
4: Ensure that the container's root filesystem is mounted as read only
5: Ensure that incoming container traffic is bound to a specific host interface
6: Ensure that the 'on-failure' container restart policy is set to '5'
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that the host's process namespace is not shared
2: Ensure that the host's IPC namespace is not shared
3: Ensure that host devices are not directly exposed to containers
4: Ensure that the default ulimit is overwritten at runtime if needed
5: Ensure mount propagation mode is not set to shared
6: Ensure that the host's UTS namespace is not shared
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure the default seccomp profile is not Disabled
2: Ensure that docker exec commands are not used with the privileged option
3: Ensure that docker exec commands are not used with the user=root option
4: Ensure that cgroup usage is confirmed
5: Ensure that the container is restricted from acquiring additional privileges
6: Ensure that container health is checked at runtime
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that Docker commands always make use of the latest version of their image
2: Ensure that the PIDs cgroup limit is used
3: Ensure that Docker's default bridge "docker0" is not used
4: Ensure that the host's user namespaces are not shared
5: Ensure that the Docker socket is not mounted inside any containers
6: Ensure that image sprawl is avoided
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that container sprawl is avoided
2: Ensure that the minimum number of manager nodes have been created in a swarm
3: Ensure that swarm services are bound to a specific host interface
4: Ensure that all Docker swarm overlay networks are encrypted
5: Ensure that Docker's secret management commands are used for managing secrets in a swarm cluster
6: Ensure that swarm manager is run in auto-lock mode
~~~

~~~text
Classify the Docker security titles below. Return one line per title in the format NUMBER: subject, using a short subject label. Do not repeat titles or use JSON.
Identify the subject of each title and check that every number has a label.
1: Ensure that the swarm manager auto-lock key is rotated periodically
2: Ensure that node certificates are rotated as appropriate
3: Ensure that CA certificates are rotated as appropriate
4: Ensure that management plane traffic is separated from data plane traffic
~~~

