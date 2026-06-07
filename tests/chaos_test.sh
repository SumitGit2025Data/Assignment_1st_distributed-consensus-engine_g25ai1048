#!/bin/bash

echo "=================================="
echo " Distributed Consensus Chaos Test "
echo "=================================="

echo ""
echo "[1] Stopping Leader Node (node5)..."
docker stop node5

sleep 5

echo ""
echo "[2] Restarting Leader Node (node5)..."
docker start node5

sleep 5

echo ""
echo "[3] Stopping Node3..."
docker stop node3

sleep 5

echo ""
echo "[4] Restarting Node3..."
docker start node3

sleep 5

echo ""
echo "[5] Stopping Node2..."
docker stop node2

sleep 5

echo ""
echo "[6] Restarting Node2..."
docker start node2

echo ""
echo "=================================="
echo " Chaos Test Completed Successfully "
echo "=================================="