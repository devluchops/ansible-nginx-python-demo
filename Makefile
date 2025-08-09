install:
	pip install ansible
	ansible-galaxy collection install community.docker:>=3.4.0

deploy:
	cd ansible && ansible-playbook playbooks/deploy.yml

up:
	docker compose up -d --build

down:
	cd ~/python-hola-mundo && docker compose down || docker rm -f python-hola-mundo nginx-proxy

test:
	curl http://localhost