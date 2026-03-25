# Kubernetes Tutorial: Ping-Pong App 🏓

This repository contains a practical step-by-step guide to understanding the fundamental concepts of Kubernetes, going from creating a simple Pod to managing multiple replicas using Deployments and Services. It was based on [Youtube Video](https://www.youtube.com/watch?v=xXUhepb5Ccc) from [Gustavo Leitão](https://github.com/gustavoleitao).

## 🚀 Phase 1: The Basics (Working with Pods)

First, let's build our application image and try running it in an isolated Pod.

1. **Build the Docker image:**
   ```bash
   docker build -t ping-pong-app:latest .
   ```

2. **Create the Pod in Kubernetes:**
   ```bash
   kubectl apply -f .\pod.yaml
   ```

3. **Verify the Pod is running and get its IP:**
   ```bash
   kubectl get pod
   kubectl get pod -o wide
   ```

4. **The internal IP issue:**
   If you try to "ping" the Pod's IP directly from your host (especially if you are using Windows Docker Desktop), it won't work:
   ```bash
   ping <POD_IP>
   ```
   **Boom :(** The traffic fails because this IP is internal to the Kubernetes cluster network.

5. **The temporary solution (Port-Forward):**
   To quickly access the application without formally exposing it, we use `port-forward`:
   ```bash
   kubectl port-forward ping-pong-pod 8000:8000
   ```
   *In another terminal, test the API:*
   ```bash
   curl localhost:8000/ping
   ```

6. **Cleaning up:**
   ```bash
   kubectl delete pod ping-pong-pod
   kubectl get pod -o wide
   ```

---

## 📈 Phase 2: Scalability and Resilience (Deployments)

Working with loose Pods isn't ideal. If a Pod dies, it doesn't come back. Let's use a `Deployment`.

1. **Apply the Deployment:**
   ```bash
   kubectl apply -f deployment.yaml
   kubectl get pod -o wide
   ```

2. **Scaling the application:**
   You can scale by editing the `deployment.yaml` file and applying it again, or imperatively:
   ```bash
   kubectl scale deployment ping-pong --replicas=10
   ```

3. **Testing resilience (Self-healing):**
   Delete one of the pods and watch Kubernetes automatically recreate it to maintain the desired state of replicas.
   ```bash
   kubectl delete pod <pod-name>
   kubectl get pod -o wide
   ```
   *Note: Now we have a bunch of IPs. How do we route traffic to them smartly?*

---

## 🌐 Phase 3: Communication and Load Balancing (Services)

To handle the dynamic nature of Pod IPs, we create a `Service`, which provides a fixed IP/DNS and load balances traffic across the replicas.

1. **Create the Service:**
   ```bash
   kubectl apply -f service.yaml
   ```

2. **Check the Service and its Endpoints:**
   Endpoints are the exact IPs of the Pods where the Service is routing traffic.
   ```bash
   kubectl get svc
   kubectl get endpoints ping-pong
   ```

3. **Test access via the Service:**
   ```bash
   curl http://localhost:8000/ping
   ```

---

## 🔄 Phase 4: Rolling Updates

Let's update the application so it returns the name of the Pod that answered the request, proving that load balancing is working.

1. **Edit the source code (`main`) to show the Pod name/Hostname in the response.**

2. **Build the new version of the image:**
   ```bash
   docker build -t ping-pong-app:v2 .
   ```

3. **Check the pods and endpoints being updated:**
   ```bash
   kubectl get pods
   kubectl get endpoints ping-pong
   ```

4. **Scaling and testing the routing in action:**
   ```bash
   kubectl scale deployment ping-pong --replicas=10
   kubectl get endpoints ping-pong
   ```
   *Make requests again and see the responses coming from different Pods running the `v2` version!*